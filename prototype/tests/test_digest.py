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
        block = {"text": "The guest offers a conditional example, not a measured result. <script>alert(1)</script>", "sources": ["p0001"]}
        synthesis = {"sections": [{"title": "A conditional argument", "paragraphs": [block]}]}
        if stage.startswith("map-"):
            data = {"themes": [{"title": "An argument", "arguments": [block], "qualifications": []}]}
        elif stage == "synthesis":
            data = synthesis
        elif stage.startswith("review"):
            data = {"issues": [{"severity": "material", "location": "synthesis-001", "detail": "A limitation is missing.", "sources": ["p0001"]}] if self.unresolved else [], "coverage_notes": "Fixture review, not model evaluation."}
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
        self.assertEqual(provider.calls, ["followups", "brief", "review"])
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
        self.assertIn("review-final", provider.calls)
        self.assertIn("1 unresolved", (self.folder / "digest.html").read_text())

    def test_revision_changes_only_flagged_unit(self):
        class Selective(FakeProvider):
            def complete(self, stage, system, prompt):
                raw, metadata = super().complete(stage, system, prompt)
                value = json.loads(raw)
                if stage == "review":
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

    def test_missing_response_saves_request_without_faking_output(self):
        with self.assertRaisesRegex(digest.DigestError, "Waiting for"):
            digest.run(self.folder, digest.Responses(self.root / "responses"))
        self.assertTrue((self.folder / "requests/map-001.json").exists())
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
        self.assertEqual((self.folder / "stages/map-001.incomplete.txt").read_text(), '{"themes": [')
        self.assertFalse((self.folder / "stages/map-001.json").exists())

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

    def test_chunks_cover_all_passages_once(self):
        passages = digest.parse_transcript(self.source.read_text())
        grouped = list(digest.chunks(passages, budget=1))
        self.assertEqual([p for group in grouped for p in group], passages)


if __name__ == "__main__":
    unittest.main()
