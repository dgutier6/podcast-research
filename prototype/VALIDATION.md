# Prototype validation — 2026-09-24

Fourteen automated tests pass, covering ingestion, preservation, citation structure, safe rendering, resumption, changed-source rejection, API truncation, readable recovery after failed revision, and unresolved issues.

Both reference transcripts were prepared locally: capital markets has 93 passages and Sierra has 218. Only Sierra was sent to Anthropic for this live trial, as explicitly authorized by the user.

## Sierra live trial

Claude Sonnet 4.6 completed six evidence maps, synthesis, unresolved questions, research follow-ups, brief, and automated review. The first synthesis request timed out at four minutes. A ten-minute timeout allowed it to complete without regenerating the maps. Full-document revision then hit the 16,000-token output limit. No completed revision or final review exists.

The initial draft has approximately 11,518 prose words, including a 1,719-word brief, versus roughly 4,865 words in the approved reference after excluding citation links. It has 19 synthesis themes and 11 research follow-ups, compared with 12 and 6 in the reference. It is too long and too repetitive to reproduce the approved reading experience.

Source spot-checks found an altered sales-versus-token example, omitted retailer volume/cost details, an added independence assumption in the reliability illustration, omission of Taylor's ChatGPT-memory qualification, and an unsupported assertion about his use of a virtual sandbox. The board-entry chronology was preserved correctly. This was a focused source comparison, not an exhaustive factual audit or audio verification.

The reviewer returned 29 entries, including confirmations of accurate statements. It caught some errors but missed consequential ones. Its issue count is not an accuracy score.

## Recovery fixes

Requests now allow ten minutes. Links display timestamps, and review findings link to source passages. Future failed revisions preserve a readable initial draft automatically. Future truncated responses are saved for diagnosis but excluded from completed checkpoints. These changes do not retroactively recover the already-truncated response from this trial.

The local trial retains its generated draft, raw stage checkpoints, and an assessment with 278 verified local links/anchors. API credentials are not stored in these artifacts or the repository. Run outputs remain excluded from version control.

Completed responses reported 260,083 input tokens and 43,357 output tokens. This excludes the timed-out synthesis and truncated revision; it is not a complete billing total.

## Next changes before another live trial

- Give the brief and total document an explicit reading-length budget informed by the approved reference.
- Require thematic consolidation and selective research follow-ups.
- Check individual claims directly against cited passages, including exact numerical scenarios; require actionable discrepancies, not confirmations.
- Revise sections separately to avoid whole-document output overflow.
- Retest Sierra before processing another episode.
