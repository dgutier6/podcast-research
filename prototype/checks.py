"""Deterministic source checks for draft units. Standard library only; no model calls.

These checks never judge meaning. They verify mechanical facts a model reviewer can
silently skip: that figures and quotation marks in a draft actually occur in the source,
and that a model audit examined every sentence carrying a number, condition or forecast.
A passing result is not proof of accuracy; a flag is a prompt to look, not a verdict.
"""
import re

UNITS = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
         "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
         "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
         "nineteen": 19}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
        "eighty": 80, "ninety": 90}
SCALES = {"hundred": 100, "grand": 1e3, "thousand": 1e3, "million": 1e6, "billion": 1e9, "trillion": 1e12}
SUFFIX = {"grand": 1e3, "k": 1e3, "m": 1e6, "mm": 1e6, "bn": 1e9, "b": 1e9, "t": 1e12}
HEDGES = re.compile(r"\b(?:would|could|might|may|if|assuming|assumes|assumed|estimates?|estimated|"
                    r"expects?|expected|forecasts?|projects?|projected|predicts?|predicted|"
                    r"roughly|approximately|hypothetical|illustrative|illustration)\b", re.I)
DIGITS = re.compile(r"(?<![\w.])\$?(\d[\d,]*(?:\.\d+)?)(?:\s?(%|percent\b|x\b|times\b|grand\b|k\b|mm\b|m\b|bn\b|b\b|t\b|hundred\b|thousand\b|million\b|billion\b|trillion\b))?", re.I)
WORDS = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)*")


def _clean(value):
    return round(float("%.6g" % value), 6)


def numbers(text):
    """Return [(value, start, end)] for figures written as digits or number words."""
    found = []
    for m in DIGITS.finditer(text):
        raw = m.group(1).replace(",", "")
        if raw.endswith("."):
            continue
        try:
            value = float(raw)
        except ValueError:
            continue
        unit = (m.group(2) or "").lower()
        if unit in SCALES:
            value *= SCALES[unit]
        elif unit in SUFFIX:
            value *= SUFFIX[unit]
        found.append((_clean(value), m.start(), m.end()))
    # Number words: "two", "twenty-five", "a billion", "two hundred fifty". Bare "one"/"a" are
    # pronouns and articles, so they count only as part of a larger quantity.
    tokens = []
    for m in WORDS.finditer(text):
        for part in m.group().lower().split("-"):
            tokens.append((part, m.start(), m.end()))
    i = 0
    while i < len(tokens):
        word = tokens[i][0]
        nxt = tokens[i + 1][0] if i + 1 < len(tokens) else ""
        if word in ("a", "an") and nxt in SCALES:
            kind, current, total = "start", 1, 0
            j = i + 1
        elif word in UNITS or word in TENS:
            kind, current, total = "start", 0, 0
            j = i
        else:
            i += 1
            continue
        first, count = i, 0
        while j < len(tokens):
            w = tokens[j][0]
            if w in UNITS and kind in ("start", "tens", "hundred", "scale"):
                current, kind = current + UNITS[w], "unit"
            elif w in TENS and kind in ("start", "hundred", "scale"):
                current, kind = current + TENS[w], "tens"
            elif w == "hundred" and kind in ("unit", "start") and (current or kind == "start"):
                current, kind = (current or 1) * 100, "hundred"
            elif w in SCALES and w != "hundred" and kind in ("unit", "tens", "hundred", "start") and (current or total):
                total, current, kind = total + current * SCALES[w], 0, "scale"
            elif (w == "and" and kind in ("hundred", "scale") and j + 1 < len(tokens)
                  and (tokens[j + 1][0] in UNITS or tokens[j + 1][0] in TENS)):
                j += 1
                continue
            else:
                break
            count += 1
            j += 1
        value = total + current
        lone = tokens[first][0] in ("one", "zero") and j - first == 1
        if count and not lone:
            found.append((_clean(value), tokens[first][1], tokens[j - 1][2]))
        i = max(j, i + 1)
    found.sort(key=lambda item: item[1])
    return found


def number_values(text):
    return {v for v, _, _ in numbers(text)}


def squash(text):
    """Lowercase letters/digits only, single spaces, for punctuation-insensitive matching."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


QUOTE = re.compile(r"“([^”]{1,600})”|\"([^\"]{1,600})\"")


def quotations(text):
    """Return quoted spans with at least three words per fragment (shorter ones are scare quotes)."""
    found = []
    for m in QUOTE.finditer(text):
        span = m.group(1) or m.group(2)
        for fragment in re.split(r"…|\.\.\.|\s[—–]\s|\[[^\]]*\]", span):
            if len(squash(fragment).split()) >= 3:
                found.append(fragment.strip())
    return found


def neighbours(passages, cited, radius=2):
    ids = [p["id"] for p in passages]
    keep = set()
    for i, pid in enumerate(ids):
        if pid in cited:
            keep.update(ids[max(0, i - radius):i + radius + 1])
    return keep


def source_issues(key, unit, passages, extra_text=""):
    """Check every figure and quotation in a unit against its cited passages.

    Returns (issues, stats). Severity: material when the figure or quotation occurs nowhere in
    the source; minor when it occurs only in a passage the paragraph did not cite or sit beside.
    """
    by_id = {p["id"]: p for p in passages}
    all_numbers = {}
    for p in passages:
        for value in number_values(p["text"]):
            all_numbers.setdefault(value, p["id"])
    metadata_numbers = number_values(extra_text)
    squashed = {p["id"]: squash(p["text"]) for p in passages}
    issues, checked_numbers, checked_quotes = [], 0, 0
    for index, paragraph in enumerate(unit["paragraphs"], 1):
        cited = [r for r in paragraph["sources"] if r in by_id]
        context = neighbours(passages, set(cited))
        context_numbers = set()
        for pid in context:
            context_numbers |= number_values(by_id[pid]["text"])
        context_text = " ".join(squashed[pid] for pid in context)
        seen = set()
        for value, start, end in numbers(paragraph["text"]):
            if value in seen:
                continue
            seen.add(value)
            checked_numbers += 1
            excerpt = paragraph["text"][max(0, start - 30):end + 30].strip()
            if value in context_numbers or value in metadata_numbers:
                continue
            elsewhere = all_numbers.get(value)
            if elsewhere:
                issues.append({"severity": "minor", "location": key, "sources": cited,
                    "detail": "Paragraph %d states %s (…%s…), which is not in its cited passages or their neighbours but appears in %s. Fix the citation or verify the figure." % (index, _show(value), excerpt, elsewhere)})
            else:
                issues.append({"severity": "material", "location": key, "sources": cited,
                    "detail": "Paragraph %d states %s (…%s…), which appears nowhere in the source. It may be a derived figure; verify the arithmetic against the source or remove it." % (index, _show(value), excerpt)})
        for quote in quotations(paragraph["text"]):
            checked_quotes += 1
            needle = squash(quote)
            if needle in context_text:
                continue
            if any(needle in text for text in squashed.values()):
                issues.append({"severity": "minor", "location": key, "sources": cited,
                    "detail": "Paragraph %d quotes “%s”, which is exact but not in its cited passages or their neighbours. Fix the citation." % (index, quote)})
            else:
                issues.append({"severity": "material", "location": key, "sources": cited,
                    "detail": "Paragraph %d puts “%s” in quotation marks, but that wording is not in the source. Paraphrase without quotation marks or quote exactly." % (index, quote)})
    return issues, {"numbers": checked_numbers, "quotations": checked_quotes}


def _show(value):
    return ("%d" % value) if value == int(value) and abs(value) < 1e15 else ("%g" % value)


SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z“\"(])")


def uncovered_sentences(text, spans):
    """Sentences whose figures, conditions or forecast words lie outside every audited span.

    `spans` are (start, end) offsets into whitespace-normalized `text`.
    """
    risk = [(s, e) for _, s, e in numbers(text)] + [(m.start(), m.end()) for m in HEDGES.finditer(text)]
    missed = []
    for s, e in risk:
        if not any(a <= s and e <= b for a, b in spans):
            missed.append(s)
    if not missed:
        return []
    bounds, begin = [], 0
    for m in SENTENCE.finditer(text):
        bounds.append((begin, m.start()))
        begin = m.end()
    bounds.append((begin, len(text)))
    return [text[a:b] for a, b in bounds if any(a <= s < b or (b == len(text) and s >= a) for s in missed)]
