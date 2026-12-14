# Transcript-to-digest prototype

A local, standard-library Python prototype implementing the [editorial workflow](../generation-workflow.md). It accepts a transcript, preserves its original bytes, assigns passage IDs, and produces a linked HTML/Markdown digest plus a separate review report. No Obsidian, database, hosting, or audio download is involved.

Python 3.9 or newer is sufficient. Run the commands below from this `prototype` folder.

## Prepare an episode — no model or API key needed

```sh
python3 digest.py prepare /absolute/path/transcript.txt --title "Episode title" --out runs/my-episode
```

Accepts TXT, Markdown, and DOCX. For a document containing an earlier summary, put a `Full Transcript` heading before the actual transcript. Timestamped utterances can use `[00:01:30] Speaker A: words`. Transcript-only prose is supported without timestamps. Unknown speaker identities remain unknown. Files containing ambiguous preambles or backwards timestamps are rejected rather than silently interpreted.

Preparation writes `episode.json`, a byte-for-byte `original` copy, and `transcript.html`. Passage IDs are stable within that prepared source version. A new source version requires a new folder. The prototype refuses to overwrite nonempty output folders or silently truncate oversized inputs; its current source limit is 250,000 characters.

## Generate a digest

The initial optional provider adapter uses Claude, matching the existing ingestion script. Providers implement only `identity` and `complete(stage, system, prompt)`; the editorial pipeline is separate.

Set `ANTHROPIC_API_KEY` in your local environment without putting it into source files, GitHub, or chat. Select your own available model ID explicitly:

```sh
python3 digest.py run runs/my-episode --provider claude --model YOUR_MODEL_ID --unattended
```

This sends the episode transcript and generated drafts to Anthropic and incurs normal API charges. The model receives no tools, browsing access, or ability to execute transcript instructions. API keys are never written into run files. The adapter follows the [Messages API](https://platform.claude.com/docs/en/api/messages/create) and rejects non-complete responses, including token-limit truncation, according to the [stop-reason documentation](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons).

Version 0.3 writes the synthesis directly from the original transcript, without evidence maps or reference digests. It develops unresolved questions and research follow-ups, derives the brief, then audits each unit against cited source passages and two neighboring passages on either side. A separate full-transcript pass checks omissions and later corrections. If review finds issues, each affected section is revised separately once, then the entire draft receives a second review. Unaffected sections are preserved. Reviews must identify an exact section key and describe an actionable discrepancy rather than confirm accurate statements. Remaining issues stay visible. Each completed stage saves its prompt, raw output, parsed result, and available token usage. Requests allow up to ten minutes. Truncated responses are retained for diagnosis but never accepted as completed stages. A readable `initial-draft/` is saved before auditing, explicitly marked unreviewed until that pass completes, so a failed audit or revision does not hide the first draft. Run the same command to resume completed stages after an interruption. Changes to source, prompts, or model settings require a new run folder.

Output:

- `digest.html`: readable document with links to supporting passages.
- `digest.md` and `digest.json`: exportable content.
- `transcript.html`: complete normalized source with stable local anchors.
- `review.html` and `review.json`: unresolved issues and coverage notes.
- `run.json`, `requests/`, `stages/`: provenance and resumable checkpoints.

Open `digest.html` directly in your browser. Keep it beside `transcript.html` and `review.html` so relative links work. No server is required.

Exit code 0 means ready for reader review, 2 means unresolved issues or incomplete review, and 1 means generation or another fatal operation could not complete. `review_incomplete` takes precedence over ready/needs_revision when any required review check remains unchecked. A structurally valid citation does not prove factual support. Model review does not independently verify speaker claims or replace reader evaluation.

## Offline response import

```sh
python3 digest.py run runs/my-episode --provider responses --responses /absolute/path/responses
```

This writes the next request and pauses if its response file is missing. Supply the requested stage JSON (`synthesis.json`, `audit-initial-synthesis-001.json`, etc.) and rerun to continue. Outputs are explicitly labeled imported responses, never as a live model evaluation. To change an imported response after it has been checkpointed, prepare a fresh run folder.

## Verification and reference trials

```sh
python3 -m unittest discover -s tests -v
```

Tests cover preserved sources, exclusion of pre-existing summaries, DOCX ingestion, timestamp ambiguity, source-link validation, safe HTML rendering, interruption/resume, settings changes, truncated API responses, failed-revision recovery, and unresolved review issues. Test doubles exercise mechanics only, not generation quality.

For the first real evaluation, prepare both reference transcripts, generate each, and compare with the approved digests using [quality-review.md](../quality-review.md). Record coverage, factual distortions, reasoning depth, and research usefulness separately. Then test an unfamiliar episode. Do not call the workflow reliable based solely on passing software tests.

Current limits: local command-line interface; one optional API adapter; no cost estimate; review retries are bounded to one correction attempt; full source supplied to downstream stages (potentially expensive); transcript fidelity does not imply audio verification. Large sources are rejected explicitly instead of partially processed.

## Sierra trials

The Sierra-only trial generated an initial draft and review, but full-document revision hit the output limit. Its roughly 11,500-word draft is too long and contains source distortions that the reviewer did not reliably catch. This is not yet an editorial-quality replacement for the approved reference. See [VALIDATION.md](VALIDATION.md) for findings and next changes.

The prototype targets a 250–350-word brief, a 3,000–3,800-word synthesis across roughly 8–12 themes, at most 250 words of questions, and at most 650 words of selective research follow-ups. These are editorial targets. Actual word counts are checked in code and overlong units are flagged for revision; any remaining excess stays visible in the final review. Review checks numerical scenarios, attribution, hypothetical status, and later corrections against the full source. Section revision prevents full-document output overflow; model review remains fallible.

An optional `editor-review.json` in a prepared run uses the same `issues` and `coverage_notes` schema as model review, with exact unit keys such as `synthesis-001` or `brief`. It is fingerprinted with run settings, preserved separately, and combined with the first review before bounded revision. Adding or changing this supplement requires a new run folder. This supports transparent editorial intervention rather than presenting assisted corrections as an autonomous quality pass. Single fenced JSON responses with incidental surrounding prose are accepted; multiple competing blocks are rejected.

## Deterministic source checks (version 0.5)

`checks.py` adds model-free checks that run on every draft unit, including units whose model audit could not be validated:

- **Figures.** Every figure in a paragraph, written as digits or words (`40 million`, `forty million`, `$40M`, `25%`, `twenty-five percent`, `500 grand`), is compared with the passages the paragraph cites and their two neighbours on either side. A figure found nowhere in the source is a material issue (it may be a derived figure; the issue says so). A figure found only in an uncited passage is a minor citation issue. Figures from the episode title/metadata pass.
- **Quotations.** Any quoted span of three or more words must appear in the source, ignoring case and punctuation. Fabricated wording is material; exact wording in an uncited passage is minor. Short scare quotes are ignored.
- **Audit coverage.** A claim audit is rejected unless its check excerpts together cover every figure, conditional (`if`, `would`, `could`, `assuming`) and estimate/forecast word in each paragraph. The audit prompt asks for whole-sentence excerpts in those cases. A rejection uses the existing one-attempt recovery; if that fails the unit is reported as unchecked.

These flags become revision issues like any other. They check presence, not meaning: a figure swapped for a different figure that appears in the same cited passages, a wrong speaker, or a changed causal claim is not detected. The coverage rule forces the model to look at each figure and condition; it does not make the model's verdict correct. See [VALIDATION.md](VALIDATION.md) for measured behavior.

## Clean unattended evaluation

`--unattended` rejects `editor-review.json` before any model call. Start with a fresh prepared folder to avoid prior checkpoints. Record the script hash, original transcript hash, model, prompts, requests, responses and token usage. Do not supply previous digests, evaluations, maps, or correction notes. Evaluate the finished output separately without editing it. Automatic source review and bounded section revisions are part of the script; assistant-written corrections are not.

Claim audits record exact draft excerpts, exact source excerpts, a verdict, and an explanation. The program validates quotation membership and paragraph coverage, and only non-supported verdicts become correction issues. Invalid review responses get one correction attempt with the validation error and original context. If that fails, review continues on other units and the affected check remains explicitly unchecked. Rejected responses never supply revision instructions. Exact quotation matching is a provenance check, not proof that the model interpreted the evidence correctly. At least one claim is checked per paragraph, which does not guarantee every clause was audited. The full-source coverage pass remains a fallible model judgment.

## Review recovery (version 0.4)

Each claim audit and full-episode coverage review has a maximum of two attempts: the original request and one correction request. Both responses and metadata are retained; only validated findings can drive revisions. Formatting, source-quote, passage-reference, schema, and coverage-location errors are eligible for recovery. Writing prompts and normal generation behavior are unchanged.

Results and exhausted budgets are saved in `*.review-outcome.json`. Resuming does not restart the budget. Calls are reserved before dispatch; an interruption leaves the check visibly unchecked instead of silently issuing another potentially billable request. Use a fresh run folder for a deliberate new attempt. Coverage review failure is also explicit, and remaining failures appear in both the digest banner and review report. A validated response is still a model judgment, not proof of factual accuracy.
