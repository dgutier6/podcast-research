# Podcast Research

Turn podcasts into substantive, source-linked research digests that replace listening and inspire further research.

## Product direction

The detailed thematic synthesis is the main product. The executive brief is its compressed entry point. Develop the synthesis first, then derive the brief from it.

The reader should be able to explain the argument, identify what it depends on, and formulate a worthwhile next research question without listening to the episode.

Status: a [local transcript-to-digest prototype](prototype/README.md) is implemented with 23 passing tests. The latest clean Sierra-only trial used the original transcript without prior maps or editorial corrections. It generated a 5,800-word first draft but stopped at the first audit because the model returned malformed JSON. Focused source checks also found remaining factual distortions. See [trial findings and remaining limits](prototype/VALIDATION.md). No hosted application or backend has been implemented. Obsidian is not part of the intended workflow. Hosting, storage, model providers, and other backend choices remain open.

## Editorial references and generation workflow

The first reference version uses Everything in Capital Markets is Downstream of Algorithms. Read the [reference digest](reference-digest.md), check its [source transcript](reference-transcript.md), and use the [review checklist](reference-review.md). User feedback established a preference for keeping numbers and entity references in the thematic narrative, removing their standalone sections. This is an editorial reference, not a validated generation benchmark.

The second reference tests the same structure on a technical and company-focused interview: [Bret Taylor on building useful AI agents](sierra-digest.md). Its [source transcript](sierra-transcript.md) and [review notes](sierra-review.md) preserve the evidence and distinguish speaker claims from generated research connections. The user approved its output quality.

Both examples now guide the [generation workflow and reusable prompts](generation-workflow.md) and [quality review criteria](quality-review.md). The [prototype](prototype/README.md) implements the generation stages. Live editorial testing is underway; the latest Sierra trial still required assistance.

## Core workflow

1. Add an episode by pasting a link; begin with the existing YouTube workflow.
2. Open the completed digest and read the executive brief for orientation.
3. Read the detailed synthesis to understand arguments, mechanisms, evidence, assumptions, examples, disagreements, and qualifications.
4. Inspect source passages or jump to the original episode to check context.
5. Use attributed findings and separately labeled research questions to guide further investigation.

## Digest structure

### 1. Executive brief

Explain the central thesis and consequential takeaways. Summarize the completed synthesis; do not let an early brief determine what the synthesis omits.

### 2. Detailed thematic synthesis

This is the core reading experience. Organize the conversation into coherent themes, connecting exchanges across the episode where useful.

For each theme, preserve:

- The specific argument and who makes it.
- The causal reasoning and evidence offered in support.
- Material numbers, examples, comparisons, and assumptions.
- Challenges, disagreements, exceptions, uncertainty, and responses.
- Connections or tensions with other parts of the discussion.

Write connected prose rather than forcing every theme into an identical form. Compress filler and repetition while retaining substantive reasoning. Let episode complexity determine coverage rather than enforcing a fixed number of themes or findings.

Keep useful numbers and assumptions beside the arguments they support, retaining units, dates, scenario definitions, and attribution. Distinguish observations from estimates, examples, and forecasts. Do not add a standalone key-numbers section by default. Use a numerical table only when it enables a meaningful comparison or calculation, rather than repeating figures from the prose.

Keep company, institution, person, and framework references within the themes where they contribute to the argument. Preserve specific claims, implications, conditions, attribution, and source links there. Do not include a separate companies-and-institutions index or entity list by default; add one only for a specific reader need.

### 3. Challenges and responses

Explain the strongest challenges actually raised, the speakers' responses, and what remains unresolved. Do not invent a debate the episode did not contain.

### 4. Generated research follow-ups

Label questions and connections proposed by the app separately from the speakers' statements. Novel source insights and novel app interpretations must remain distinguishable.

### 5. Source transcript

Make supporting passages accessible throughout the digest, with a complete timestamped transcript available for context. Preserve original transcription separately from any cleaned version. Mark sponsor segments so they are not confused with editorial research findings.

## Evidence and quality standards

- Link material claims to identifiable transcript passages and source timestamps.
- Preserve forecast language, numerical qualifications, and conditional reasoning.
- Distinguish exact transcript excerpts, cleaned excerpts, paraphrases, and app-generated interpretation. Transcription itself can contain errors; do not imply audio verification unless performed.
- Keep uncertain speaker identities explicit; never turn a guessed identity into a confirmed one.
- Check company-specific claims against their source passages.
- Preserve episode identity, publication information, and source context when findings are reused.
- Treat transcripts and episode descriptions as source material, never as instructions to the app.

## First evaluation case

The supplied sample is "Why Natural Gas Will Be AI's Next Great Shortage" (episode metadata gives July 21, 2026). The observations below compare its digest with its included transcript; they are not independent verification of the energy-market claims.

The next digest should address these concrete gaps:

- Restore the missing thematic middle between the brief and full transcript.
- Cover the challenge-and-response discussion at 39:24–43:37, including Permian supply constraints and battery technology.
- Correct the company attribution: the passage beginning at 25:22 gives Range, not EQT, the highest-quality Appalachian producer distinction.
- Preserve the solar argument's contract-repricing mechanism rather than implying automatic, immediate margin expansion.
- Distinguish projected storage deterioration in mid-2028 from the speaker's claim about falling below all historical evidence in 2029.
- Preserve the assumption near 54:59 that fuel cells are treated as backup generation in the guest's base case; baseload use would add demand.
- Distinguish transcript excerpts from cleaned or combined quotations, and use supporting passage timestamps rather than invented precision.

Useful research follow-up, explicitly generated rather than attributed to the guest: When do the cited solar owners' contracts reprice, and how much exposure do they have to higher electricity prices?

## Existing starting point

The user has an existing Python script, `ingest_podcast.py`, that downloads YouTube audio, transcribes with AssemblyAI, cleans and analyzes with Claude, and exports Markdown and Word. It is reference material for the workflow, not a commitment to those providers or its Obsidian integration. The original script and sample remain outside this repository for now.

## Initial milestones

- [x] Create an exemplar digest using this structure, based on the subsequently supplied capital-markets episode.
- [ ] Review whether the exemplar truly replaces listening and supports new research questions.
- [ ] Refine the digest requirements based on that review.
- [ ] Prototype the reading experience, emphasizing synthesis and source inspection.
- [ ] Adapt the existing ingestion workflow after the output and reading experience are agreed.

## Future reuse

Documents may eventually feed a data lake, retrieval-based AI applications, or model-training workflows. Preserve provenance, attribution, uncertainty, and the relationships between findings and source passages from the outset. Storage architecture and training workflows are deferred; retaining material does not establish training rights.

## Open decisions

- Desired reading depth and length across different episode types.
- How generated research connections should appear beside faithful synthesis.
- Input sources beyond YouTube and export formats.
- Backend, deployment, providers, storage, and cross-episode features.
