# Prototype validation — 2026-09-24

## Completed

- Twelve automated tests pass. They exercise ingestion, source preservation, citation structure, safe rendering, interruption/resume, changed-source rejection, API truncation handling, and bounded revision with unresolved issues.
- The capital-markets source exports to 93 source passages, matching the existing reference transcript. Its earlier summary is excluded from the normalized evidence. Five evidence-map segments cover 90,369 source-text characters.
- The Sierra transcript exports to 218 source passages, matching the existing reference transcript. Six evidence-map segments cover 100,519 source-text characters.
- Both prepared runs retain their input files and complete local HTML transcripts.

These reference-ingestion checks used the transcript text exports previously extracted from the supplied documents. The code also supports DOCX directly; a synthetic DOCX test verifies paragraph/run extraction.

## Not yet completed

No live API generation has been performed. No API key was available in the session. The tests use explicitly identified test doubles and establish software behavior, not digest quality. They do not validate the model's factual support judgments.

Next: supply a local API credential, choose an available model, generate both reference digests, and compare them with the approved examples using the editorial checklist. Record material errors, omissions, reading depth, and research value. Then run an unfamiliar episode before claiming repeatability.

Local prepared transcripts and model run artifacts are excluded from version control through `prototype/.gitignore`.
