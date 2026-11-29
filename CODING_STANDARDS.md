# Coding standards

Read this when reviewing a change. It holds the judgement calls: what a reviewer has to read for, because no check can. Anything a check can decide lives in a check (see the last section), not here.

## One rule, every surface

A rule about scoring exists in up to five places. A change to the rule is complete when all of them say the same thing, in one commit:

1. the rubric: `archetypes/handoff_NN_*.md` (scoring guide, and the judge prompt it embeds)
2. the Python judge: `archetypes/archetype_NN_*.py`
3. the owning agent: `skill/guide-instructional-design-plugin/agents/guide-*.md`
4. the pipeline, when the rule is about combining scores: `guide_pipeline.py` and `guide_base.py`, and their counterpart in `agents/guide-synthesizer.md`, `agents/guide-curriculum-alignment.md` and `skills/pipeline/SKILL.md`
5. the edge cases the rule decides: `archetypes/edge_cases_NN.json`

The Python pipeline and the plugin agents are two implementations of the same rules, and no check ties them together. For any change to how scores are computed, capped, or combined, name the matching line in the other implementation, or say why there is none.

A changed judge prompt gets a new judge `version`.

## Edge cases hold the artifact

A case's sent fields (`input`, `artifact` or `output`, `context`, `reference`) hold what the artifact's author would have written. The judgement of it goes in `reasoning`, `notes`, `reviewer_notes` or `expected_scores.rationale`, which are not sent. The check catches known wording; the reviewer reads for the rest:

- A fault is shown by what the artifact does or omits, not by a line that names the fault.
- A `reference` is material the author had (objectives, a blueprint, a plan), never the right answer.
- A `title` or `label` may state the verdict, because it is not sent.

An expected score is decided from the rubric rows and recorded with the row that decided it. A score changed after seeing a judge's score says so in the case's notes.

## Claims match their evidence

- **STATUS marks.** `verified` means a person checked it by hand. `tested` means an automated check or a judge run passed. `open` means not done or not confirmed. A row carries the weakest mark that applies to anything in it; split the row when part of it is done.
- **Figures.** A number in `STATUS.md`, `CHANGELOG.md`, the README, or a pull request is copied from tool output or a result file, and says what it counts (per round, in every round, of how many). Re-compute a figure you did not just produce.
- **Carried results.** A result scored on an earlier commit says so. A change to what a judge is sent, or to a judge prompt, makes earlier live scores for those cases history: say they are not re-run, or re-run them.
- **Scope of a claim.** "Every", "all", and "no longer" are claims about the whole repository. State what was read ("a keyword scan and a full read of archetypes 04 to 09") when that is less than everything.

## Pull request descriptions

The description is true of the branch's last commit. When later commits change a claim, the checklist, or the scope, the description changes with them. A long-running pull request keeps a short description and puts its log in `STATUS.md` or `self-evaluations/`.

A gate that must hold before merge is set in GitHub (draft state, a required check), not written in the description.

## Sources and licensing

- Cite the edition that was read. A claim attributed to a source is something that source says.
- IBSTPI, ATD and ISPI material is referenced by pointer and paraphrase, with the independence notice; their text, figures and rubrics are never reproduced.
- Everything in the repository is Apache-2.0: figures are drawn in code, and no stock or third-party image is added.

## Prose

Plain words, plain hyphens, and sentences a practitioner outside instructional design can follow. Console output from Python stays ASCII.

## Decided by checks, not by this file

`python check_versions.py` (version sites, archetype, dimension and agent counts), `python test_judge_schemas.py` (dimension keys and output format), `python run_edge_cases.py` (case shape, stated overalls, doubled text, verdict wording), `python smoke_test_pipeline.py` (pipeline arithmetic), `python skill/build_skill.py` with a clean `git diff -- skill` (generated references, agent keys), and `python docs/build_rubric_docx.py --check` (printable rubric). When a review finds a mistake that a fixed pattern would have caught, add the pattern to one of these.
