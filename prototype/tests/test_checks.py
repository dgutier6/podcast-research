from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import checks

REPO = Path(__file__).resolve().parents[2]


def values(text):
    return [v for v, _, _ in checks.numbers(text)]


class NumberTests(unittest.TestCase):
    def test_digits_words_scales_and_units_share_one_value(self):
        self.assertEqual(values("$1.5 billion"), [1.5e9])
        self.assertEqual(values("a billion dollars"), [1e9])
        self.assertEqual(values("twenty-five percent"), values("25%"))
        self.assertEqual(values("two to three times"), [2, 3])
        self.assertEqual(values("two hundred fifty"), [250])
        self.assertEqual(values("two thousand five hundred"), [2500])
        self.assertEqual(values("one hundred and five"), [105])
        self.assertEqual(values("1,719 words"), [1719])
        self.assertEqual(values("my 500 grand check"), values("$500,000"))

    def test_pronouns_and_articles_are_not_figures(self):
        self.assertEqual(values("one of the founders said no one knows a few things"), [])

    def test_dates_contribute_their_figures(self):
        self.assertEqual(values("March 10, 2026"), [10, 2026])


class QuotationTests(unittest.TestCase):
    def test_scare_quotes_are_ignored_and_ellipsis_fragments_checked_separately(self):
        self.assertEqual(checks.quotations("They call them “journeys” and “goals and guardrails”."), ["goals and guardrails"])
        self.assertEqual(checks.quotations("He said “we ship every day … and we measure it”."),
                         ["we ship every day", "and we measure it"])


class SourceIssueTests(unittest.TestCase):
    PASSAGES = [
        {"id": "p1", "text": "Intro."},
        {"id": "p2", "text": "Revenue could double to forty million if churn falls. We ship every single day."},
        {"id": "p3", "text": "Churn was 12 percent last year."},
        {"id": "p4", "text": "Unrelated."},
        {"id": "p5", "text": "Unrelated."},
        {"id": "p6", "text": "Unrelated."},
        {"id": "p7", "text": "They hired 300 people."},
    ]

    def run_unit(self, text, sources, extra=""):
        return checks.source_issues("unit", {"paragraphs": [{"text": text, "sources": sources}]}, self.PASSAGES, extra)

    def test_supported_figures_and_quotes_pass_across_digits_and_words(self):
        issues, stats = self.run_unit("Revenue could reach $40 million. He says “we ship every single day”.", ["p2"])
        self.assertEqual(issues, [])
        self.assertEqual(stats, {"numbers": 1, "quotations": 1})

    def test_neighbouring_passage_counts_as_cited_context(self):
        issues, _ = self.run_unit("Churn was 12%.", ["p2"])
        self.assertEqual(issues, [])

    def test_figure_found_only_elsewhere_is_minor(self):
        issues, _ = self.run_unit("Churn was 12%.", ["p7"])
        self.assertEqual([i["severity"] for i in issues], ["minor"])
        self.assertIn("p3", issues[0]["detail"])

    def test_figure_found_nowhere_is_material(self):
        issues, _ = self.run_unit("Churn was 17%.", ["p3"])
        self.assertEqual([i["severity"] for i in issues], ["material"])
        self.assertIn("appears nowhere", issues[0]["detail"])

    def test_episode_metadata_may_supply_a_figure(self):
        self.assertEqual(self.run_unit("Recorded in 2026.", ["p3"], "Episode, March 2026")[0], [])

    def test_fabricated_quote_is_material_and_misplaced_quote_is_minor(self):
        fabricated, _ = self.run_unit("He says “we never miss a single deadline”.", ["p2"])
        self.assertEqual([i["severity"] for i in fabricated], ["material"])
        misplaced, _ = self.run_unit("He says “we ship every single day”.", ["p7"])
        self.assertEqual([i["severity"] for i in misplaced], ["minor"])

    def test_swapped_figure_present_in_same_passages_is_not_detected(self):
        # Documented limitation: presence is checked, not which figure belongs where.
        issues, _ = self.run_unit("Churn was 300 percent.", ["p3", "p7"])
        self.assertEqual(issues, [])


class CoverageTests(unittest.TestCase):
    def test_every_figure_and_hedge_must_fall_inside_an_audited_span(self):
        text = "Revenue grew. The guest says it could double to 40 million next year."
        self.assertEqual(checks.uncovered_sentences(text, [(0, 13)]), ["The guest says it could double to 40 million next year."])
        self.assertEqual(checks.uncovered_sentences(text, [(14, len(text))]), [])
        # A fragment that omits the figure leaves the sentence uncovered.
        self.assertEqual(len(checks.uncovered_sentences(text, [(14, 34)])), 1)

    def test_plain_sentences_need_no_coverage(self):
        self.assertEqual(checks.uncovered_sentences("The guest explains the mechanism.", []), [])


def load_reference(prefix):
    """Passages and cited paragraphs from an approved reference digest in the repository root."""
    passages, current = [], None
    for line in (REPO / (prefix + "-transcript.md")).read_text(encoding="utf-8").splitlines():
        heading = re.match(r"## (t\d+)\s*$", line)
        if heading:
            current = {"id": heading.group(1), "text": ""}
            passages.append(current)
        elif current is not None and not re.match(r"\*\[[\d:]+\]\*\s*$", line):
            current["text"] += " " + line
    for passage in passages:
        passage["text"] = " ".join(passage["text"].split())
    known = {p["id"] for p in passages}
    paragraphs = []
    for line in (REPO / (prefix + "-digest.md")).read_text(encoding="utf-8").splitlines():
        cited = [c for c in re.findall(r"\]\(" + prefix + r"-transcript\.md#(t\d+)\)", line) if c in known]
        if cited and not line.startswith("|"):
            text = " ".join(re.sub(r"\[[^\]]*\]\([^)]*\)", "", line).split())
            paragraphs.append({"text": text, "sources": cited})
    return passages, paragraphs


class ApprovedReferenceTests(unittest.TestCase):
    """The checks must stay quiet on digests the user approved; otherwise they cry wolf."""

    def check_reference(self, prefix, minimum_figures):
        if not (REPO / (prefix + "-digest.md")).exists():
            self.skipTest("reference digest not present")
        passages, paragraphs = load_reference(prefix)
        self.assertGreater(len(paragraphs), 40)
        flagged, figures = [], 0
        for paragraph in paragraphs:
            issues, stats = checks.source_issues(prefix, {"paragraphs": [paragraph]}, passages)
            flagged += issues
            figures += stats["numbers"]
        self.assertGreaterEqual(figures, minimum_figures, "loader may have stopped finding figures")
        self.assertEqual(flagged, [], [i["detail"] for i in flagged])

    def test_capital_markets_reference_has_no_flags(self):
        self.check_reference("reference", 10)

    def test_sierra_reference_has_no_flags(self):
        self.check_reference("sierra", 10)


if __name__ == "__main__":
    unittest.main()
