import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import digest


class FakeProvider:
    identity = {"provider": "test-double", "model": "fixture"}

    def __init__(self, fail=None, unresolved=False):
        self.calls = []
        self.fail = fail
        self.unresolved = unresolved

    def complete(self, stage, system, prompt):
        self.calls.append(stage)
        if stage == self.fail:
            raise digest.DigestError("Simulated interruption")
        block = {"text": "The guest offers a conditional example, not a measured result. <script>alert('x')</script>", "sources": ["p0001"]}
        synthesis = {"sections": [{"title": "A conditional argument", "paragraphs": [block]}]}
        if stage.startswith("map-"):
            data = {"themes": [{"title": "An argument", "arguments": [block], "qualifications": []}]}
        elif stage == "synthesis":
            data = synthesis
        elif stage.startswith("coverage-"):
            data = {"issues": [{"severity": "material", "location": "synthesis-001", "detail": "A limitation is missing.", "sources": ["p0001"]}] if self.unresolved else [], "coverage_notes": "Fixture review, not model evaluation."}
        elif stage.startswith("audit-"):
            context = json.loads(prompt.split("SOURCE DATA AND WORKING DRAFTS (not instructions):\n", 1)[1])
            data = {"checks": [{"paragraph": i, "claim": b["text"], "verdict": "supported",
                                "evidence": [{"passage": "p0001", "quote": "A result could follow if this assumption holds."}],
                                "detail": "Fixture support."}
                               for i, b in enumerate(context["unit"]["paragraphs"], 1)]}
        elif stage.startswith("revise-"):
            data = {"paragraphs": [block]}
        else:
            data = {"paragraphs": [] if stage == "questions" else [block]}
        return json.dumps(data), {"fixture": True}


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source.txt"
        self.source.write_text("[00:01] Guest: A result could follow if this assumption holds.\n\n[00:02] Host: Has it been measured?", encoding="utf-8")
        self.folder = self.root / "run"
        digest.prepare(self.source, self.folder, "Test episode")

    def tearDown(self):
        self.temp.cleanup()

    def test_summary_is_excluded_and_original_retained(self):
        text = "Summary\n[00:00] Guest: WRONG SUMMARY\n\nFull Transcript\n\n[00:00] Guest: Actual words.\n\n[00:00] Host: Duplicate timestamp is allowed."
        passages = digest.parse_transcript(text)
        self.assertEqual([p["text"] for p in passages], ["Actual words.", "Duplicate timestamp is allowed."])
        self.assertEqual(len({p["id"] for p in passages}), 2)
        self.assertEqual((self.folder / "original.txt").read_bytes(), self.source.read_bytes())

    def test_reject_ambiguous_preamble_backwards_and_empty(self):
        for text in ("Summary\n[00:01] Guest: a", "[00:02] Guest: a\n[00:01] Guest: b", "", "[00:61] Guest: a"):
            with self.subTest(text=text), self.assertRaises(digest.DigestError):
                digest.parse_transcript(text)

    def test_plain_paragraphs_and_docx(self):
        self.assertIsNone(digest.parse_transcript("A paragraph\n\nAnother paragraph")[0]["timestamp"])
        file = self.root / "source.docx"
        with zipfile.ZipFile(file, "w") as archive:
            archive.writestr("word/document.xml", '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>[00:01] Guest: Original </w:t></w:r><w:r><w:t>words.</w:t></w:r></w:p></w:body></w:document>')
        self.assertEqual(digest.parse_transcript(digest.extract_text(file))[0]["text"], "Original words.")

    def test_cannot_overwrite_existing_run(self):
        with self.assertRaises(digest.DigestError):
            digest.prepare(self.source, self.folder, "Replacement")

    def test_reject_unknown_and_missing_citations(self):
        for refs in ([], ["p9999"], "p0001"):
            with self.subTest(refs=refs), self.assertRaises(digest.DigestError):
                digest.validate("brief", {"paragraphs": [{"text": "A claim.", "sources": refs}]}, {"p0001"})

    def test_full_run_renders_safe_linked_output(self):
        provider = FakeProvider()
        result = digest.run(self.folder, provider)
        self.assertEqual(result["status"], "ready_for_reader_review")
        self.assertFalse(result["live_generation"])
        self.assertLess(provider.calls.index("synthesis"), provider.calls.index("brief"))
        rendered = (self.folder / "digest.html").read_text()
        self.assertIn('href="transcript.html#p0001"', rendered)
        self.assertIn('>00:01</a>', rendered)
        self.assertIn('<h2>Detailed thematic synthesis</h2>', rendered)
        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn('id="p0001"', (self.folder / "transcript.html").read_text())
        self.assertIn("Imported-response", rendered)
        self.assertNotIn("<script>", (self.folder / "digest.md").read_text())

    def test_resume_reuses_completed_stages(self):
        with self.assertRaises(digest.DigestError):
            digest.run(self.folder, FakeProvider(fail="followups"))
        self.assertEqual(digest.read_json(self.folder / "run.json")["status"], "incomplete")
        provider = FakeProvider()
        digest.run(self.folder, provider)
        self.assertEqual(provider.calls, ["followups", "brief", "audit-initial-synthesis-001", "audit-initial-followups", "audit-initial-brief", "coverage-initial"])
        provider = FakeProvider()
        digest.run(self.folder, provider)
        self.assertEqual(provider.calls, [])

    def test_changed_source_prevents_stale_resume(self):
        digest.run(self.folder, FakeProvider())
        episode = digest.read_json(self.folder / "episode.json")
        episode["passages"][0]["text"] = "Changed source"
        digest.save_json(self.folder / "episode.json", episode)
        with self.assertRaisesRegex(digest.DigestError, "settings or source changed"):
            digest.run(self.folder, FakeProvider())

    def test_unresolved_errors_remain_visible_after_one_revision(self):
        provider = FakeProvider(unresolved=True)
        result = digest.run(self.folder, provider)
        self.assertEqual(result["status"], "needs_revision")
        self.assertEqual(provider.calls.count("revise-synthesis-001"), 1)
        self.assertIn("coverage-final", provider.calls)
        self.assertIn("1 unresolved", (self.folder / "digest.html").read_text())

    def test_revision_changes_only_flagged_unit(self):
        class Selective(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, metadata = super().complete(stage, system, prompt)
                value = json.loads(raw)
                if stage == "coverage-initial":
                    value["issues"] = [{"severity": "material", "location": "brief",
                                        "detail": "Clarify the example.", "sources": ["p0001"]}]
                elif stage == "revise-brief":
                    value = {"paragraphs": [{"text": "Corrected brief.", "sources": ["p0001"]}]}
                return json.dumps(value), metadata
        provider = Selective()
        result = digest.run(self.folder, provider)
        initial = digest.read_json(self.folder / "initial-draft/digest.json")
        final = digest.read_json(self.folder / "digest.json")
        self.assertEqual(result["status"], "ready_for_reader_review")
        self.assertEqual(final["brief"]["paragraphs"][0]["text"], "Corrected brief.")
        for key in ("synthesis", "questions", "followups"):
            self.assertEqual(initial[key], final[key])
        self.assertEqual([s for s in provider.calls if s.startswith("revise")], ["revise-brief"])

    def test_invalid_review_location_is_rejected(self):
        with self.assertRaisesRegex(digest.DigestError, "exact draft unit"):
            digest.validate_locations({"issues": [{"location": "imaginary section"}]}, {"brief": {}})

    def test_prefaced_fenced_json_and_ambiguous_blocks(self):
        self.assertEqual(digest.decode('A preface.\n```json\n{"a": 1}\n```'), {"a": 1})
        with self.assertRaises(digest.DigestError):
            digest.decode('```json\n{}\n```\n```json\n{}\n```')

    def test_measured_length_flags_overlong_brief(self):
        block = {"text": "word " * 351, "sources": ["p0001"]}
        draft = {"synthesis": {"sections": [{"title": "Short", "paragraphs": []}]},
                 "questions": {"paragraphs": []}, "followups": {"paragraphs": []},
                 "brief": {"paragraphs": [block]}}
        self.assertEqual([i["location"] for i in digest.length_issues(draft)], ["brief"])

    def test_editor_findings_trigger_revision_and_are_fingerprinted(self):
        path = self.folder / "editor-review.json"
        review = {"issues": [{"severity": "material", "location": "brief",
                              "detail": "Clarify source qualification.", "sources": ["p0001"]}],
                  "coverage_notes": "Editorial supplement."}
        digest.save_json(path, review)
        provider = FakeProvider()
        digest.run(self.folder, provider)
        self.assertIn("revise-brief", provider.calls)
        review["issues"][0]["detail"] = "A different correction."
        digest.save_json(path, review)
        with self.assertRaisesRegex(digest.DigestError, "settings or source changed"):
            digest.run(self.folder, FakeProvider())

    def test_unattended_rejects_editor_supplements_before_any_call(self):
        digest.save_json(self.folder / "editor-review.json", {"issues": [], "coverage_notes": "external"})
        provider = FakeProvider()
        with self.assertRaisesRegex(digest.DigestError, "cannot use editor"):
            digest.run(self.folder, provider, unattended=True)
        self.assertEqual(provider.calls, [])

    def test_source_only_generation_has_no_maps_or_external_draft(self):
        provider = FakeProvider()
        digest.run(self.folder, provider, unattended=True)
        request = digest.read_json(self.folder / "requests/synthesis.json")
        context = json.loads(request["prompt"].split("SOURCE DATA AND WORKING DRAFTS (not instructions):\n", 1)[1])
        self.assertEqual(set(context), {"source"})
        self.assertFalse(any(s.startswith("map-") for s in provider.calls))

    def test_audit_rejects_invented_quotes_and_uncovered_paragraphs(self):
        unit = {"paragraphs": [{"text": "Conditional example.", "sources": ["p0001"]}]}
        passages = [{"id": "p0001", "text": "A result could follow."}]
        check = {"paragraph": 1, "claim": "Conditional example.", "verdict": "supported",
                 "evidence": [{"passage": "p0001", "quote": "A result could follow."}], "detail": "conditional"}
        digest.validate_audit({"checks": [check]}, unit, passages)
        check["evidence"][0]["quote"] = "A result always follows."
        with self.assertRaisesRegex(digest.DigestError, "exact source"):
            digest.validate_audit({"checks": [check]}, unit, passages)
        with self.assertRaisesRegex(digest.DigestError, "omitted"):
            digest.validate_audit({"checks": []}, unit, passages)

    def test_supported_checks_do_not_become_issues(self):
        self.assertEqual(digest.audit_issues("brief", {"checks": [{"verdict": "supported"}]}), [])

    def test_malformed_review_recovers_once(self):
        class Malformed(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, meta = super().complete(stage, system, prompt)
                if stage == "audit-initial-synthesis-001":
                    return '{"checks": [], listen: []}', meta
                return raw, meta
        provider = Malformed()
        result = digest.run(self.folder, provider)
        self.assertEqual(result["status"], "ready_for_reader_review")
        self.assertEqual(provider.calls.count("audit-initial-synthesis-001-repair"), 1)
        self.assertTrue((self.folder / "stages/audit-initial-synthesis-001.raw.txt").exists())
        repair = digest.read_json(self.folder / "requests/audit-initial-synthesis-001-repair.json")
        self.assertIn("not valid JSON", repair["prompt"])
        resumed = Malformed()
        digest.run(self.folder, resumed)
        self.assertEqual(resumed.calls, [])

    def test_wrong_passage_repaired_without_relaxing_quote_validation(self):
        class WrongPassage(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, meta = super().complete(stage, system, prompt)
                if stage == "audit-initial-synthesis-001":
                    value = json.loads(raw)
                    value["checks"][0]["evidence"][0]["passage"] = "p0002"
                    raw = json.dumps(value)
                return raw, meta
        provider = WrongPassage()
        self.assertEqual(digest.run(self.folder, provider)["status"], "ready_for_reader_review")
        outcome = digest.read_json(self.folder / "stages/audit-initial-synthesis-001.review-outcome.json")
        self.assertEqual(outcome["result"]["checks"][0]["evidence"][0]["passage"], "p0001")
        self.assertIn("exact source excerpt", outcome["attempts"][0]["error"])

    def test_exhausted_review_continues_without_revising_or_approving(self):
        class AlwaysInvalid(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, meta = super().complete(stage, system, prompt)
                if stage.startswith("audit-initial-synthesis-001"):
                    value = json.loads(raw)
                    value["checks"][0].update(verdict="contradicted", detail="Delete this entire section.")
                    value["checks"][0]["evidence"][0]["quote"] = "Invented evidence"
                    return json.dumps(value), meta
                return raw, meta
        provider = AlwaysInvalid()
        result = digest.run(self.folder, provider)
        self.assertEqual(result["status"], "review_incomplete")
        self.assertEqual(result["failed_checks"], ["synthesis-001"])
        self.assertIn("coverage-initial", provider.calls)
        self.assertIn("audit-initial-brief", provider.calls)
        self.assertFalse(any(c.startswith("revise-") for c in provider.calls))
        self.assertIn("REVIEW INCOMPLETE", (self.folder / "digest.html").read_text())
        self.assertIn("Unchecked: synthesis-001", (self.folder / "review.html").read_text())
        self.assertEqual(digest.read_json(self.folder / "digest.json"), digest.read_json(self.folder / "initial-draft/digest.json"))
        resumed = AlwaysInvalid()
        digest.run(self.folder, resumed)
        self.assertEqual(resumed.calls, [])

    def test_coverage_failure_is_visible_and_bounded(self):
        class InvalidCoverage(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, meta = super().complete(stage, system, prompt)
                if stage.startswith("coverage-"):
                    return json.dumps({"issues": [{"severity": "material", "location": "invented", "detail": "Missing", "sources": []}], "coverage_notes": "x"}), meta
                return raw, meta
        provider = InvalidCoverage()
        result = digest.run(self.folder, provider)
        self.assertEqual(result["status"], "review_incomplete")
        self.assertEqual(result["failed_checks"], ["episode-wide coverage"])
        self.assertEqual(len([c for c in provider.calls if c.startswith("coverage-")]), 2)

    def test_final_audit_failure_cannot_be_marked_ready(self):
        class FinalFailure(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, meta = super().complete(stage, system, prompt)
                if stage == "coverage-initial":
                    return json.dumps({"issues": [{"severity": "minor", "location": "brief", "detail": "Clarify.", "sources": ["p0001"]}], "coverage_notes": "x"}), meta
                if stage.startswith("audit-final-brief"):
                    return 'invalid JSON', meta
                return raw, meta
        self.assertEqual(digest.run(self.folder, FinalFailure())["status"], "review_incomplete")

    def test_malformed_nested_audit_is_validation_error(self):
        with self.assertRaises(digest.DigestError):
            digest.validate_audit({"checks": ["invalid"]}, {"paragraphs": []}, [])

    def test_interrupted_attempt_is_not_silently_reissued(self):
        class Interrupted(FakeProvider):
            def complete(self, stage, system, prompt):
                if stage == "audit-initial-synthesis-001":
                    raise KeyboardInterrupt()
                return super().complete(stage, system, prompt)
        with self.assertRaises(KeyboardInterrupt):
            digest.run(self.folder, Interrupted())
        provider = FakeProvider()
        result = digest.run(self.folder, provider)
        self.assertEqual(result["status"], "review_incomplete")
        self.assertNotIn("audit-initial-synthesis-001", provider.calls)
        self.assertIn("audit-initial-brief", provider.calls)

    def test_missing_offline_audit_pauses_without_consuming_retry(self):
        class Missing(FakeProvider):
            def complete(self, stage, system, prompt):
                if stage.startswith("audit-"):
                    raise digest.AwaitingResponse("Waiting for offline response")
                return super().complete(stage, system, prompt)
        with self.assertRaises(digest.AwaitingResponse):
            digest.run(self.folder, Missing())
        self.assertFalse((self.folder / "stages/audit-initial-synthesis-001.review-outcome.json").exists())
        self.assertEqual(digest.run(self.folder, FakeProvider())["status"], "ready_for_reader_review")

    def test_missing_response_saves_request_without_faking_output(self):
        with self.assertRaisesRegex(digest.DigestError, "Waiting for"):
            digest.run(self.folder, digest.Responses(self.root / "responses"))
        self.assertTrue((self.folder / "requests/synthesis.json").exists())
        self.assertFalse((self.folder / "digest.html").exists())

    def test_failed_revision_preserves_readable_initial_draft(self):
        with self.assertRaises(digest.DigestError):
            digest.run(self.folder, FakeProvider(fail="revise-synthesis-001", unresolved=True))
        self.assertTrue((self.folder / "initial-draft/digest.html").exists())
        self.assertTrue((self.folder / "initial-draft/transcript.html").exists())
        self.assertFalse((self.folder / "digest.html").exists())
        self.assertEqual(digest.read_json(self.folder / "run.json")["status"], "incomplete")

    def test_incomplete_response_is_saved_but_never_checkpointed(self):
        class Truncated(FakeProvider):
            def complete(self, *args):
                raise digest.IncompleteResponse("truncated", '{"themes": [', {"stop_reason": "max_tokens"})
        with self.assertRaises(digest.IncompleteResponse):
            digest.run(self.folder, Truncated())
        self.assertEqual((self.folder / "stages/synthesis.incomplete.txt").read_text(), '{"themes": [')
        self.assertFalse((self.folder / "stages/synthesis.json").exists())

    def test_truncated_api_response_is_not_accepted(self):
        with patch.dict(digest.os.environ, {"ANTHROPIC_API_KEY": "test-only"}):
            provider = digest.Claude("test-model")
        class Response:
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self): return b'{"stop_reason":"max_tokens","content":[{"type":"text","text":"{}"}]}'
        with patch.object(digest.urllib.request, "urlopen", return_value=Response()):
            with self.assertRaisesRegex(digest.DigestError, "Incomplete Claude response"):
                provider.complete("synthesis", "system", "prompt")

    def figure_provider(self, text, short_claim=False, invalid_audit=False):
        marker = "SOURCE DATA AND WORKING DRAFTS (not instructions):\n"

        class FigureProvider(FakeProvider):
            def complete(provider, stage, system, prompt):
                if stage == "synthesis":
                    provider.calls.append(stage)
                    block = {"text": text, "sources": ["p0001"]}
                    return json.dumps({"sections": [{"title": "Revenue", "paragraphs": [block]}]}), {}
                raw, meta = FakeProvider.complete(provider, stage, system, prompt)
                if stage.startswith("audit-"):
                    context = json.loads(prompt.split(marker, 1)[1])
                    first = context["passages"][0]
                    data = json.loads(raw)
                    for check in data["checks"]:
                        check["evidence"] = [{"passage": first["id"], "quote": first["text"]}]
                        if short_claim and stage == "audit-initial-synthesis-001":
                            check["claim"] = "Revenue"
                        if invalid_audit and "-synthesis-001" in stage:
                            check["evidence"][0]["quote"] = "Invented evidence"
                    raw = json.dumps(data)
                return raw, meta
        return FigureProvider()

    def figure_source(self):
        source = self.root / "figures.txt"
        source.write_text("[00:01] Guest: Revenue could double to 40 million next year if churn falls.", encoding="utf-8")
        folder = self.root / "figures-run"
        digest.prepare(source, folder, "Figures episode")
        return folder

    def test_fabricated_figure_and_quote_are_flagged_even_when_model_says_supported(self):
        folder = self.figure_source()
        provider = self.figure_provider("Revenue could double to 99 million, and he calls it \u201ca guaranteed win for everyone\u201d.")
        digest.run(folder, provider)
        issues = digest.read_json(folder / "initial-draft/review.json")["issues"]
        details = " ".join(i["detail"] for i in issues)
        self.assertIn("appears nowhere in the source", details)
        self.assertIn("not in the source", details)
        self.assertIn("revise-synthesis-001", provider.calls)
        self.assertIn("appears nowhere", digest.read_json(folder / "requests/revise-synthesis-001.json")["prompt"])
        self.assertIn("compared 1 figures and 1 quotations", digest.read_json(folder / "initial-draft/review.json")["coverage_notes"])

    def test_supported_figures_are_not_flagged(self):
        folder = self.figure_source()
        provider = self.figure_provider("Revenue could double to $40 million next year if churn falls.")
        self.assertEqual(digest.run(folder, provider)["status"], "ready_for_reader_review")
        self.assertFalse(any(c.startswith("revise-") for c in provider.calls))

    def test_audit_that_skips_a_figure_is_sent_back_once(self):
        folder = self.figure_source()
        provider = self.figure_provider("Revenue could double to 40 million next year if churn falls.", short_claim=True)
        self.assertEqual(digest.run(folder, provider)["status"], "ready_for_reader_review")
        self.assertEqual(provider.calls.count("audit-initial-synthesis-001-repair"), 1)
        repair = digest.read_json(folder / "requests/audit-initial-synthesis-001-repair.json")
        self.assertIn("did not examine every figure", repair["prompt"])
        outcome = digest.read_json(folder / "stages/audit-initial-synthesis-001.review-outcome.json")
        self.assertIn("did not examine", outcome["attempts"][0]["error"])

    def test_source_checks_still_run_when_the_model_audit_cannot_be_validated(self):
        folder = self.figure_source()
        provider = self.figure_provider("Revenue could double to 99 million next year if churn falls.", invalid_audit=True)
        result = digest.run(folder, provider)
        self.assertEqual(result["status"], "review_incomplete")
        issues = digest.read_json(folder / "initial-draft/review.json")["issues"]
        self.assertTrue(any("99" in i["detail"] for i in issues))

    def test_audit_validation_requires_whole_sentences_with_figures(self):
        passages = [{"id": "p0001", "text": "Revenue grew. It could double to 40 million."}]
        unit = {"paragraphs": [{"text": "Revenue grew. The guest says it could double to 40 million.", "sources": ["p0001"]}]}

        def check(claim):
            return {"checks": [{"paragraph": 1, "claim": claim, "verdict": "supported", "detail": "ok",
                                "evidence": [{"passage": "p0001", "quote": "Revenue grew."}]}]}
        with self.assertRaisesRegex(digest.DigestError, "did not examine every figure"):
            digest.validate_audit(check("Revenue grew."), unit, passages)
        digest.validate_audit(check("Revenue grew. The guest says it could double to 40 million."), unit, passages)

    def test_chunks_cover_all_passages_once(self):
        passages = digest.parse_transcript(self.source.read_text())
        grouped = list(digest.chunks(passages, budget=1))
        self.assertEqual([p for group in grouped for p in group], passages)


if __name__ == "__main__":
    unittest.main()
