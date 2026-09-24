# Digest quality review

Use with the [generation workflow](generation-workflow.md) to assess source fidelity and whether a digest replaces listening while supporting research. This is not a numerical scoring system.

## Source fidelity

- [ ] Episode identity and metadata match the supplied source; unknown details remain unknown.
- [ ] Material claims are attributed correctly; uncertain speaker identities remain explicit.
- [ ] Source links resolve to passages that support the associated claims.
- [ ] Numbers retain units, periods, scenario definitions, and conditions.
- [ ] Forecasts, estimates, company claims, and hypothetical illustrations are distinguishable from verified observations.
- [ ] Qualifications, disagreements, responses, and later corrections are preserved.
- [ ] Quotations are exact transcript excerpts; paraphrases and cleaned wording are distinguishable.
- [ ] Sponsor messages and previews are not mistaken for independent editorial evidence.
- [ ] Generated connections are labeled and not attributed to speakers.
- [ ] Review claims describe what was actually checked; transcript review is not audio verification or independent fact-checking.

An unchecked item represents an unresolved check, not necessarily an identified error. Correct known material distortions before marking a digest ready.

## Editorial assessment

Assess each criterion as **strong**, **needs revision**, or **insufficient evidence**, with a concrete example supporting the judgment.

| Criterion | Question |
| --- | --- |
| Replaces listening | Can the reader explain the substantive arguments without returning to the recording? |
| Reasoning and specificity | Are mechanisms, examples, comparisons, and assumptions preserved alongside conclusions? |
| Coverage | Are important ideas across the entire episode represented, including later corrections? |
| Readability | Does connected prose explain the reasoning without filler or needless repetition? |
| Brief | Does it orient the reader and faithfully compress the completed synthesis? |
| Research value | Are follow-ups specific, grounded, and accompanied by useful ways to investigate them? |
| Proportionality | Does depth reflect the episode rather than a fixed quota? |

Do not require a key-numbers table or company inventory. The user preferred numbers and entities within thematic prose. Use comparison tables only when they do analytical work.

## Reference cases

The user approved the revised [capital-markets digest](reference-digest.md), including removal of standalone numbers and entity lists.

The user described the [Sierra digest](sierra-digest.md) as a quality output. It is a reference for technical explanation, pricing tradeoffs, attribution, and separation of speaker claims from generated research. Check illustrative reliability calculations, conditions behind outcome pricing, and the chronology of the OpenAI board discussion especially carefully.

The earlier natural-gas sample exposed useful failure modes: reversed company attribution, omitted contract-repricing mechanisms, conflated forecast dates, and lost base-case assumptions. Apply those lessons without importing its episode-specific conclusions into other digests.

User approval establishes an editorial preference, not factual ground truth or proof of automated reliability.

## Review report

Record:

1. Episode, source version, digest version, and reviewer.
2. Actual review scope: full transcript or sampled passages, link checks, and audio or external checks only if performed.
3. Material errors found and corrections made, with passage references.
4. Remaining uncertainty, omissions, and checks not performed.
5. Editorial judgments with supporting examples.
6. Readiness: ready for reader review, needs revision, or blocked by missing evidence.
7. Reader feedback, distinguishing explicit feedback from reviewer inference.

## Testing the future pipeline

Run the workflow on both preserved reference transcripts. Compare generated outputs against the sources and these criteria. Record generation settings and prompt versions so differences can be investigated. Test additional episodes to assess generalization. A single successful output or a model's self-assessment does not establish repeatability.
