# Prototype validation — 2026-09-24

Twenty-three automated tests pass, covering ingestion, preservation, citation structure, safe rendering, resumption, changed-source rejection, API truncation, readable recovery after failed revision, unresolved issues, selective section revision, and invalid review locations.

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

## Version 0.2 changes

- Give the brief and total document an explicit reading-length budget informed by the approved reference.
- Require thematic consolidation and selective research follow-ups.
- Check individual claims directly against cited passages, including exact numerical scenarios; require actionable discrepancies, not confirmations.
- Revise sections separately to avoid whole-document output overflow.
- Retest Sierra before processing another episode.

The above changes are implemented as prompt guidance and bounded section revision. The second Sierra-only trial is complete; results follow below.

## Sierra second trial — 2026-09-24

The Sierra-only trial completed synthesis, brief, source review, individual section revisions, and final review. It used Claude Sonnet 4.6 and reused the six unchanged mapping requests by exact fingerprint. A separate assistant source audit supplemented the model review; this is an assisted trial, not autonomous editorial validation.

| Measure | First trial | Second automatic trial |
| --- | ---: | ---: |
| Total prose words | 11,518 | 5,547 |
| Executive brief | 1,719 | 322 |
| Synthesis themes | 19 | 13 |
| Research follow-ups | 11 | 6 |
| Revision completed | No | Yes |

The synthesis is 4,320 words versus a 3,000–3,800-word target; questions are 255 versus a 250-word ceiling. Follow-ups are 650 words. The automatic run ends with `needs_revision`. A separate reader copy is 5,676 words after focused source corrections and restored coverage, versus approximately 4,865 in the approved reference.

The new reviewer still included confirmations in its issue list, missed errors, and underestimated word counts. Code now measures lengths directly. Revisions corrected the missing ChatGPT-memory qualification, the added independence assumption, and hypothetical supplier proportions. The pricing ratio was restored but its interpretation still needed clarification. The healthcare/car-insurance conflation survived automatic revision.

The reader copy makes those remaining focused corrections; states the unnamed retailer’s 2–3x conversations and roughly unchanged total costs separately; attributes automation figures to Taylor; removes a garbled website name; restores his small-team-versus-competitive-growth counterargument and channel-substitution qualifications; and uses Taylor/the host consistently. Original automatic results remain unchanged. These checks are focused transcript comparisons, not exhaustive fact-checking or audio verification.

Recovery: the first review returned a valid fenced JSON object preceded by prose. The parser initially rejected it. It now accepts one unambiguous fenced object and the saved response was recovered without a second API call. Original review usage metadata was unavailable after that parse failure; usage totals would therefore be incomplete. Future completed responses save metadata before parsing.

Next quality experiment: build a fresh synthesis directly from source instead of anchoring on fallible old maps, then verify a compact claim/evidence ledger. Do not process another episode as part of this Sierra-only authorization.

## Clean unattended Sierra trial — version 0.3

The source-only test used the identical original transcript and a frozen script snapshot. No maps, reference digests, previous output checkpoints, or editor corrections were supplied. The `--unattended` option rejects editorial supplements. Twenty-three automated tests pass; they test workflow mechanics, not editorial quality.

The run generated a complete first draft, then **stopped at its first source audit**. The model returned an unquoted `listen` key in otherwise JSON-like output. The script rejected the malformed response. There was no completed audit, automatic revision, or final review. It remains `incomplete`; the generated draft is preserved unchanged and labeled unreviewed.

| Section | Actual words | Target |
| --- | ---: | ---: |
| Synthesis | 4,227 | 3,000–3,800 |
| Brief | 476 | 250–350 |
| Questions | 289 | At most 250 |
| Follow-ups | 808 | At most 650 |
| Total | 5,800 | — |

Post-run assistant source checks found continuing errors in the memory claim and attribution, healthcare versus auto-insurance examples, and the added independence assumption in the reliability illustration. The brief incorrectly groups customer service with coding as having co-located context by design, even though the source discusses fragmented customer-service systems. Retailer volume/cost detail and the lean-team competitive counterargument remain missing. The pricing ratios and post-firing OpenAI board chronology were preserved. These are focused source checks of the unreviewed draft, not an evaluation of a completed automatic review/revision cycle.

**Result: failed unattended trial.** Removing old maps alone did not eliminate known distortions. Next, make structured review responses reliable (with validation and bounded automatic recovery), then test whether the review actually detects and fixes errors without editorial assistance. Preserve this failed run for comparison. No post-run corrections were applied to its output.

## New-episode test: Foundry Robotics × Hanabi Capital

The user supplied https://www.youtube.com/watch?v=TiEDulsFbd8. The same version 0.3 script used for the clean Sierra run processed this episode with no code or prompt changes, inherited checkpoints, or editorial corrections. Original English YouTube auto-captions were retrieved, retained, and grouped into 65 timestamped passages without wording edits or inferred speaker labels. The episode is approximately 33 minutes; normalized source length is 5,769 words including timestamp markers.

The complete untouched draft contains 4,076 prose words: synthesis 2,665 across 12 themes; brief 504; questions 286; follow-ups 621. The first audit then failed exact-source validation: it cited p0005 for “very quickly it became clear that,” which appears in p0006. No automatic revision or final review completed. Status remains `incomplete`.

This failure is different from Sierra’s malformed JSON: the response parsed, but its evidence reference was wrong. The strict validator caught it; the workflow did not recover automatically.

Input quality also matters. The uploader description identifies Adarsh Kulkarni and Mike Volpi, but the captions garble the guest name and the digest repeats that garbling. A dollar comparison is ambiguous in the captions; the draft adds a per-unit/contract-structure interpretation not explicit in that source. Audio verification was not performed, and no guessed correction was applied. This was a limited post-run inspection, not exhaustive quality evaluation.

The generated draft remains unchanged. Source metadata, original captions, frozen script, requests, raw responses, run status, and output hashes are preserved locally under `prototype/runs/foundry-hanabi-TiEDulsFbd8-unattended/`. Code remains unchanged with 23 previously passing mechanical tests; no claim of editorial reliability follows from those tests.

## Review recovery — version 0.4

Thirty-one mechanical tests pass. New regressions cover recovery from malformed JSON, correction of a quote attached to the wrong source passage, failed-attempt isolation, rejected findings never driving revisions, invalid coverage locations, final-review failure preventing approval, resumed exhausted budgets, and interrupted-call reservation.

The script now retries a failed review once with the original evidence and validation feedback. Other reviews continue if both attempts fail. Unchecked sections and failed episode-wide coverage remain visible, and the final status is `review_incomplete`; they cannot be treated as passing. Raw rejected responses and attempt histories are preserved. Generation and writing prompts were not changed.

This validates recovery mechanics using controlled responses, not live-model repair success or editorial accuracy. The existing Sierra and Foundry runs remain unchanged. The user approved the Foundry reading experience (depth, organization and research follow-ups); that editorial approval is separate from the earlier pipeline failures.

## Deterministic source checks — version 0.5, 2026-12-14

Fifty-one automated tests pass (31 prior, 20 new). No live model was called; the changes were tested with fixtures and with the two approved reference digests.

**False alarms on approved digests.** Run on the capital-markets and Sierra reference digests against their own transcripts, using each paragraph's cited passages, the checks examined 41 distinct per-paragraph figures and 4 quotations (18 and 3 in capital markets; 23 and 1 in Sierra) and raised no flags. The first run flagged one figure: a speaker said "500 grand" and the digest correctly wrote $500,000. The parser was extended to treat "grand" as a thousand. **That fix was made after seeing the flag on these same digests, so zero flags is not an out-of-sample result.** The sample is small because the approved digests keep few figures; a regression test keeps this measurement repeatable. It is not evidence about digests generated with different habits.

**Sensitivity on seeded errors.** One figure in each digest paragraph that contains one was changed to a different figure (fixed random seed), and a fabricated quotation was appended to every paragraph. The checks caught 18 of 22 changed figures and 112 of 112 fabricated quotations. The four missed changes replaced a figure with one that already appears in the cited passages or their neighbours (for example 10, 15, 17), which presence checking cannot detect by design. This is a mechanical test of the checker alone, not a measure of how many real generation errors it would find.

**Not yet evaluated.**
- Behavior with a live model. The new audit-coverage rule makes audit responses longer and may raise the rate of repair attempts or `review_incomplete` results; this needs a live Sierra run to measure.
- Whether the flagged derived figures (arithmetic on source numbers) are common enough to cause needless revisions.
- Detection of wrong-speaker attribution, changed causal claims and dropped qualifications, which remain model-review responsibilities.
- A seeded-error evaluation of the model reviewer itself (recall on planted distortions), which would need a `review`-only command and live calls.

