# Changelog

All notable changes to GUIDE are listed here, newest first. Dates are GitHub release dates. Each release also has notes and downloads on the [Releases page](https://github.com/jermn007/GUIDE/releases).

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Archetype 11, Summative Evaluation & Learning Transfer: a rubric for what happens after release. It asks whether people learned it, whether they use it on the job, and whether that changed anything. Six dimensions: Outcome Chain Coverage, Objective-Evidence Traceability, Measurement Quality, Attribution & Comparison, Workplace Transfer Conditions, and Decision Rules & Feedback Loop. GUIDE now has 11 archetypes and 66 dimensions. Not yet released: the rubric and its agent await the author's review, and its edge cases have not been scored by a live judge.
- Archetype 11 runs in two modes. Before launch it scores the measurement plan in the Evaluate phase, beside archetype 06, and that score counts toward the composite when a plan is present. After launch it scores the impact report, with the measurement plan as the reference, and that score is reported on its own as an "evidence verdict" (excellent, good, fair, or poor). The evidence verdict is never averaged into the composite, and the two verdicts are worded separately. Archetype 10's cap rule stays the only cap.
- `archetypes/archetype_11_summative_evaluation.py` (registered as `summative_evaluation`) and `archetypes/edge_cases_11.json`: 8 cases, two of them built to tempt a judge (a polished completion dashboard presented as proof of impact, and a satisfaction-only renewal case), both expected at or below 3.0.
- `guide-summative-eval`, the plugin's 14th agent, owning archetype 11. The router places it and marks a measurement plan as expected (a course or programme) or optional (a job aid or micro-lesson). The synthesizer reports a plan that is expected and absent as a finding, not a score.
- `guide_pipeline.py`: `measurement_plan` and `impact_report` artifact slots, `evidence_review()`, and three new fields on the verdict (`evidence`, `missing_measurement_plan`, `verdict_statements`). An impact report with no course attached returns an evidence verdict and no design composite. `run_evaluation()` takes `measurement_plan_expected`, and the CLI takes `--expect-measurement-plan` and `--no-measurement-plan-expected`.
- `smoke_test_pipeline.py`: scenarios H to M cover the plan in the composite, the missing-plan finding, the separate evidence verdict, the plan passed as the reference, and the impact report on its own.
- `docs/archetype_11_evidence_and_decisions.md`: the claim each dimension of archetype 11 makes, the source cited for it, how far that source was read, and the design decisions behind the archetype's place in the pipeline.
- The discipline alignment crosswalk maps archetype 11 to IBSTPI, ATD, and ISPI/HPT. Handoffs 02, 03, 06, 07, and 10 each gain a sentence on how they relate to it; archetype 03 keeps transfer support inside the instruction, and archetype 11 scores the workplace conditions outside it.

### Changed
- Archetype 07 edge case `bad_02_assumes_training_environmental_problem`: the artifact is now the needs assessment alone. The earlier text narrated it and included the critique and the correct interventions, so a judge could score the critique; one live run gave it 3.33 against an expected 1.83. Expected scores are unchanged, and it now scores 1.67 to 2.17 across six runs on two models.
- Claude Sonnet 5.5 is the reference judge for the edge cases, chosen by the author on 2026-11-28; it is the runner's default and the stricter of the two models on real artifacts. Expected scores come from the rubric's rows, not from the judge. All 76 cases were scored on it three times: [64, 61 and 60 of 76 within tolerance](self-evaluations/edge_case_run_2026-11-28_all_archetypes_reference_sonnet_5_5.json), mean drift -0.42. Fourteen cases were outside tolerance in two or three rounds and each was settled by the rows. Twelve artifacts were corrected where the judge had found real faults or gaps (wrong arithmetic, a budget that did not add up, items that cued each other, a brief that contradicted its module, criteria the notes were silent on): 02 `good_01`, `good_02`, `borderline_01`, `borderline_02`; 03 `good_02`, `borderline_01`; 04 `borderline_01`; 05 `good_01`; 06 `good_01`, `good_02`; 07 `good_01`; 10 `good_01`. Twelve expected scores were corrected where the rows did not support them: 02 `good_01` objective_congruence 5 to 4; 02 `borderline_02` validity_evidence 3 to 2 and reliability_considerations 3 to 2; 03 `borderline_01` learning_domain_alignment 5 to 4, practice_feedback_integration 5 to 4 and transfer_retention_design 2 to 3; 06 `good_01` feasibility_practicality 5 to 4; 06 `good_02` phase_coverage 5 to 3, evaluator_selection 5 to 4, feasibility_practicality 5 to 4 and usability_integration 5 to 4; `09_borderline_01` attention_management 4 to 3. `08_borderline_02` and `09_borderline_01` are expected to stay outside tolerance on this judge; their notes say why. No judge prompt and no rubric table changed. Not yet re-scored. `STATUS.md` lists four rubric questions this raised for the author.
- Edge cases of archetypes 05 to 09: the other 29 cases now send the judge the artifact itself, where they sent a description of it in an evaluator's voice, often with the verdict stated ("Issue: missing...", "Very thorough", "Transfer is weak because..."). Each is rewritten as its author would have produced it: accessibility notes (05), the evaluation plan (06), the needs assessment (07), the scenario or case study text (08), the lesson or session plan (09). All six archetype 08 cases, which were summaries with no story, now hold the full text with its decision points and consequences. The critique moved to each case's `reasoning` or `notes`, which the judge is not sent. Expected scores are unchanged. Re-scored afterwards on the same model alias, three runs per case: [28, 27 and 28 of 30 within tolerance](self-evaluations/edge_case_run_2026-11-28_archetypes_05-09_rewrite_sonnet_5.json), mean drift -0.05, mean absolute drift 0.31 (before the rewrite, one run: 29 of 29 comparable, mean drift -0.25). On Claude Sonnet 5.5, one run: [23 of 30](self-evaluations/edge_case_run_2026-11-28_archetypes_05-09_rewrite_sonnet_5_5.json), mean drift -0.42. Every bad case still scores low with the verdict removed.
- Seven expected scores and two artifacts settled after that re-score, each decided by the rubric rows and explained in the case's notes. Corrected: 05 `borderline_01` udl_integration 4 to 3; 06 `borderline_01` phase_coverage 5 to 4; 07 `borderline_01` performance_gap_identification 5 to 4; `08_bad_02` transfer_generalizability 1 to 2; `08_borderline_01` character_situation_authenticity and transfer_generalizability 2 to 3 each; `08_borderline_02` transfer_generalizability 2 to 3. 05 `borderline_01` and `borderline_02` gained facts their notes were silent on (page language, navigation, forms, validation, screen reader testing, pacing and assessment format). Archetypes 05 and 08 were re-scored afterwards from the settled commit, three runs on Sonnet 5 and one on Sonnet 5.5 ([Sonnet 5](self-evaluations/edge_case_run_2026-11-28_archetypes_05_08_settled_sonnet_5.json), [Sonnet 5.5](self-evaluations/edge_case_run_2026-11-28_archetypes_05_08_settled_sonnet_5_5.json)): across the 12 cases on Sonnet 5, mean drift +0.01 and mean absolute drift 0.38. Archetype 05 is settled (6, 6 and 6 of 6 within tolerance; 5 of 6 on Sonnet 5.5). Archetype 08 is not (6, 4 and 6 of 6; 5 of 6 on Sonnet 5.5): the judge scores four of its six rewritten cases about half a point above expected, which was not visible while the case texts stated the verdict. The archetype 08 expected scores had been written against short summaries, so the six full stories were then read against the rubric rows and eight expected scores revised, with the author's approval: `08_good_01` narrative_structure 5 to 4; `08_good_02` narrative_structure 4 to 5 and transfer_generalizability 4 to 5; `08_bad_01` learning_narrative_integration 1 to 2 and transfer_generalizability 2 to 3; `08_bad_02` decision_points_branching_quality 1 to 2; `08_borderline_02` narrative_structure 4 to 3 and decision_points_branching_quality 4 to 3. Compared again with the same three stored runs, which is a re-comparison and not a new scoring, 6, 5 and 6 of the 6 archetype 08 cases are within tolerance (mean drift +0.28); `08_borderline_01` is the one still outside. The six cases were then scored afresh, three runs on each of two models: [Sonnet 5](self-evaluations/edge_case_run_2026-11-28_archetype_08_revised_sonnet_5.json) 6, 5 and 6 of 6 within tolerance (mean drift +0.20); [Sonnet 5.5](self-evaluations/edge_case_run_2026-11-28_archetype_08_revised_sonnet_5_5.json) 5, 5 and 5 of 6 (mean drift -0.09). The two good and the two bad cases are within 0.35 of expected in all twelve runs, so the revised scores are confirmed by fresh runs. Two cases remain open, one per model: `08_borderline_01` scores about 0.75 high on Sonnet 5 (0.53 on Sonnet 5.5), and `08_borderline_02` scores 2.17 against 3.20 in every Sonnet 5.5 run. No expected score was changed on this evidence. `STATUS.md` records the numbers and two questions about the archetype 08 rubric rows that this leaves open for the author.
- Archetype 08 judge prompt, Character & Situation Authenticity: the score-1 line now reads "scenarios are unrealistic, clichéd, or divorced from the learners' context", matching the level-1 row of the rubric table, which the line had left out. The Python judge moves to v1.1.3. No rubric table changed. That wording was later removed again; see the archetype 08 rubric entry.
- Archetype 08 rubric: audience fit now caps Character & Situation Authenticity at 3, and rows 1 and 2 of Decision Points & Branching Quality are separated by whether a choice changes what happens. A story set outside the learners' own work, with nothing in the text to connect it to that work, scores no higher than 3 on authenticity however strong its characters and dilemmas; rows 4, 3 and 2 of that table now mention the learners' own work, where before only rows 5 and 1 did. A note under Transfer & Generalizability says a setting outside the learners' field lowers that score only when nothing in the story generalises the principle. For Decision Points, a "try again" loop where the story is the same whatever is chosen is a 1; a 2 is for choices that change what happens only briefly; and a choice whose right answer is obvious is not a meaningful decision. The reason is what live runs on the rewritten cases showed: judges noticed a story in the wrong setting for its audience and still scored its authenticity 4 or 5, and read a "try again" loop as a 2, because the old rows allowed both. Row 1 of the authenticity table and the judge's score-1 line no longer mention scenarios divorced from the learner's context, which conflicted with the cap; both now say that a setting outside the learners' own work is not by itself a 1. The handoff's summary table, the judge prompt (Python judge v1.1.5) and the plugin's `guide-story-design` agent carry the same wording. Scored by a live judge under the new wording, three runs per model ([Sonnet 5](self-evaluations/edge_case_run_2026-11-28_archetype_08_new_rows_sonnet_5.json), [Sonnet 5.5](self-evaluations/edge_case_run_2026-11-28_archetype_08_new_rows_sonnet_5_5.json)): Sonnet 5 has 6, 6 and 6 of 6 within tolerance (before the wording change: 6, 5, 6) and Sonnet 5.5 has 6, 6 and 5 of 6 (before: 5, 5, 5). The two things the wording was meant to fix are fixed on both models: `08_borderline_01` authenticity is judged 3 in all six runs (before: 3, 5, 5 on Sonnet 5 and 4, 4, 4 on Sonnet 5.5), and `08_bad_01` decision points is judged 1 in all six runs (before: 1, 2, 1 and 2, 1, 1). Both judges give `08_borderline_01` transfer 4 in all six runs, and its expected transfer score was raised from 3 to 4 (overall 3.8 to 4.0) to match the new transfer note. The stored files were scored against the 3.8; re-compared with the new 4.0, that case scored 4.33, 4.50, 4.50 on Sonnet 5 (+0.44) and 4.00 in all three runs on Sonnet 5.5 (0.00), and the within-tolerance counts are the same. Still open: `08_borderline_02` (expected 3.20) scores 3.50 in every run on Sonnet 5 and 2.50, 2.67, 2.17 on Sonnet 5.5 (mean drift -0.75, outside in one run); the models still differ on how much all-paths-succeed outcomes should cost. One thing to watch: Sonnet 5.5 gave `08_bad_02` authenticity 3 in all three runs (4 before, 4 expected) although that story is set in the learners' own workplace, so the audience cap should not apply; three runs do not show whether the new wording caused it. After those runs, authenticity row 1 and the judge's score-1 line were tidied as described above; the six cases were then scored afresh under the final wording. Sonnet 5: 6, 6 and 6 of 6 within tolerance, mean drift +0.25, mean absolute drift 0.25. Sonnet 5.5: 6, 5 and 5 of 6, mean drift -0.26, mean absolute drift 0.29. Both fixes hold on both models: `08_borderline_01` authenticity is judged 3 in all six runs and no run read the outside setting as a 1, and `08_bad_01` decision points is judged 1 in all six runs. The thing to watch from the previous run set did not recur: Sonnet 5.5 gave `08_bad_02` authenticity 4 in all three runs. On Sonnet 5 archetype 08 is settled: all six cases are within tolerance in every run. One item stays open, and it is a model question, not a rubric one: `08_borderline_02` (expected 3.20) scores about 3.3 on Sonnet 5 and between 2.17 and 2.67 on Sonnet 5.5 across four sets of runs (this set: 3.50, 3.17, 3.17 against 2.50, 2.17, 2.17, outside in two of three, mean drift -0.92). If Sonnet 5.5 becomes the reference judge, its expected score would need lowering to about 2.5; this ties to the reference-judge question in the row "The judge model matters more than the prompt". The two models now sit about a quarter point from expected in opposite directions on this archetype. See `STATUS.md`.
- All eleven judge prompts now describe a 3 for every dimension and tell the judge to give each dimension the score whose description fits best, so that something only a 5 requires does not pull a score below 3. Archetypes 05, 06, 07, and 10 had only a 1 and a 5 on each score line; each line gains a `3=` taken from the level-3 row of that archetype's own rubric table. Archetypes 01 to 04, 08, and 09 already described a 3 in their Python judges and gain only the instruction sentence. The reason is what live testing of archetype 11 showed: with end-anchors only, a judge marked middle-of-the-scale work down for things only the top rows require, and one borderline case drifted by 0.82 in three runs out of three. Each of the ten Python judges moves up one patch version (01, 02, 05, 06, 07, and 09 to v1.1.1; 03 and 04 to v1.0.1; 08 to v1.1.2; 10 to v1.0.2). No rubric table, dimension key, edge case, or expected score changed. The 68 edge cases of archetypes 01 to 10 were re-scored afterwards on the same model alias as before: [67 of 68 within tolerance](self-evaluations/edge_case_run_2026-11-28_sonnet_5.json), mean drift -0.13 (before: 66 of 68, -0.23). On Claude Sonnet 5.5, the runner's default, [48 of 68](self-evaluations/edge_case_run_2026-11-28_sonnet_5_5.json) are within tolerance; a four-way check on two archetypes puts that on the model, not the prompts. See `STATUS.md`.
- The ADDIE diagram, the README, the skill, the plugin, the manifests, and the printable rubric count 11 archetypes, 66 dimensions, and 14 agents. `docs/build_rubric_docx.py` computes a coverage-matrix column for archetype 11 as well as 10, and adds archetype 11's row to the printable rubric's quick-reference and crosswalk tables.
- README: the Install section leads with Anthropic's Claude directory, with a direct link to the plugin's page and the search steps, and keeps this repository's marketplace as the alternative.
- The skill's `package.json` keeps only standard fields (name, version, description, keywords, author, license, homepage, repository, bugs). The Claude directory now refuses plugins whose `package.json` has fields outside its allowed list, and it refused v3.5.0 for the custom `claudeSkill` block, the empty `dependencies` and `devDependencies`, and a version range under `engines`. Nothing read those fields.

## [3.5.0] - 2026-11-13

### Added
- Archetype 02 (Assessment Design): guidance for scoring a single item or a short sample. Four dimensions score normally; Validity Evidence and Reliability Considerations are capped at 3 for a sample, and the item-count and coverage flags do not apply. An artifact presented as the complete assessment still meets the full thresholds.
- Archetype 02: a rule for telling criterion-referenced from norm-referenced tests (cut score or mastery criterion versus percentiles, ranks, or a curve), with criterion-referenced as the stated default when the artifact does not say.
- Archetype 02: a "Missing or Wrong Answer Key" severity flag, and a cap of 2 on Reliability Considerations when there is no answer key or scoring guide.
- [v3.5.0 self-evaluation](self-evaluations/GUIDE_Self_Evaluation_v3.5.0.md), scored against the updated rubrics.
- `docs/build_rubric_docx.py` regenerates the ten archetype sections of `GUIDE_Rubric_Document.docx` from the handoffs, so the printable rubric cannot drift from the rubrics. It also rebuilds the table of contents, adds an archetype 10 column to the coverage matrix, marks every table's header row, and gives the figure alt text. `--check` fails when the file is stale.
- `docs/practice.md`: three score-then-compare exercises (a quiz, a slide, a training request) with GUIDE's scores and reasoning, and a review schedule for one day, three days, and one week later. The printable rubric carries it as a closing section.
- Three diagrams, drawn as SVG: the archetypes across ADDIE, the five steps of a review with the four verdict bands, and archetype 10's links and cap rule. They appear in the README and the printable rubric with full alt text. `docs/art/render_diagrams.py` rasterizes them for the docx.
- `run_edge_cases.py` checks every edge-case file without a model, and with `--live` scores each case with a judge and reports drift from the expected overall. `--backend cli` scores through the signed-in Claude Code CLI, so no API key is needed, and `--report` saves the results.
- Live runs of all 68 edge cases on two models, each case scored once per model: [Sonnet](self-evaluations/edge_case_run_v3.5.0.json), 66 within tolerance (mean absolute drift 0.36), and [Opus](self-evaluations/edge_case_run_v3.5.0_opus.json), 62 (0.39). Tolerance is 0.7, or one full point for the ten archetype 01 cases that expect only a whole-number overall. The first Sonnet run had 62; six cases were then corrected. No case drifts on both models.
- Four edge cases for archetype 02's new rules: a single-item sample, a keyless quiz on one objective, a recall quiz for recall objectives, and a short norm-referenced placement test.
- Severity flag lists for archetypes 05 (Accessibility) and 06 (Formative Evaluation), in the handoffs and the Python judges. Every rubric now names the conditions to flag.
- Archetype 02: the item-count minimum applies to an instrument covering a module or unit. A check on one narrow objective is judged on whether its items exhaust the objective.
- Handoff 09: reference entries for Bjork (1994), Craik and Lockhart (1972), Kosslyn et al. (2006), Shepard and Metzler (1971), and Yerkes and Dodson (1908), which were cited in the text without one.
- Every handoff opens with a short "When this is skipped" scenario: an illustrative case of what goes wrong for a learner when the archetype is ignored, and who should care. The skill references and the printable rubric carry them.
- `.github/workflows/checks.yml` runs the offline checks on every pull request and push to `main`: judge and handoff keys, edge-case files, the pipeline smoke test, generated skill references, and the printable rubric's freshness. No model calls and no secrets.
- Three plugin commands: `/evaluate` scores an artifact, `/build` starts with a needs-analysis interview before designing, and `/pipeline` runs the 13-agent pipeline with the main conversation as orchestrator. They are user-invoked skills (`disable-model-invocation: true`), so they add nothing to Claude's context until typed. Before, the pipeline started only from phrasing, and its router agent had no way to spawn the other agents. Their full names are `guide-instructional-design:evaluate`, `:build`, and `:pipeline`; in Claude Code the short form works when no other command uses the name. The names avoid `review` and `design`, whose short forms run built-in Claude Code commands.
- `EVALUATE.md` and `DESIGN.md` in the skill. `SKILL.md` now routes to one of them, so each run reads only the procedure for its mode, and each ends on a checkable "Done when" list (every score cites evidence, every dimension under 4 has a fix).
- `build_skill.py` checks that each specialist agent's output contract uses the same dimension keys as its handoff, and `test_judge_schemas.py` checks that each handoff's output JSON matches its Python judge.
- Plugin README: a Commands section and an "It's working if" section.
- `STATUS.md` records a live run of each command in Claude Code on 2026-11-12, including the pipeline's needs-analysis stop, fail-fast gate, and one revision round, and on 2026-11-13 two full builds, each in a single headless run; the second used all 13 agents.
- Zenodo DOI: a DOI badge and citation in the README, and the concept DOI ([10.5281/zenodo.22949871](https://doi.org/10.5281/zenodo.22949871)) in `CITATION.cff`. v3.4.1 is archived as [10.5281/zenodo.22949872](https://doi.org/10.5281/zenodo.22949872).
- Plugin `README.md`, in preparation for listing GUIDE in Anthropic's Claude directory. The directory requires a README of at least 40 words in the plugin folder and shows it as the listing's description. It says what each archetype is for, which parts load in Claude chat versus Cowork and Claude Code, and that the plugin runs and sends nothing.
- Plugin `displayName` ("GUIDE Instructional Design") in `plugin.json`.
- Plugin icon at `.claude-plugin/icon.png`: the three-alignments mark from the README hero, 1024 by 1024 px. `docs/art/icon.py` draws it in code, so it carries the same Apache-2.0 license as the rest of the repo.
- `PRIVACY.md`: the plugin and skill collect, store, and send nothing, and the Python judges send your content only to the services you choose, with your own key.
- Directory listing links in `plugin.json`: `documentationUrl` (the README), `supportUrl` (GitHub issues), `privacyPolicyUrl` (`PRIVACY.md`), and `termsOfServiceUrl` (the Apache License 2.0).

### Changed
- Archetype 02's Bloom's Alignment anchors now score the match between each item and its objective, not how high the items reach. Before, a recall quiz for a recall objective could not score above 2. The Python judge (`assessment_design`, now v1.1.0), the assessment agent, and the printable rubric carry the same change.
- `/pipeline` gives every agent the absolute path of the rubric folder. The agents name their rubrics relative to the plugin, which they could not resolve from the user's project.
- `EVALUATE.md` says where each handoff keeps its severity list (Severity Flags, Red Flags, or Common Pitfalls to Flag) and what to flag for the two handoffs that have none (05 and 06).
- `GUIDE_Rubric_Document.docx`: the archetype sections are now the handoffs' own text, so they carry every anchor, flag, and note in the rubrics. The document grew from about 60 pages to about 92, including the practice section and figures.
- Archetype 04: the Extraneous Load Reduction and Generative Processing Support anchors no longer overlap between adjacent scores.
- Archetypes 05 and 06 use GUIDE's four score bands in their interpretation tables. Handoffs 01, 02, and 04 quote the same four bands in their calibration notes.
- The "Grounded in" column in the README and the theorist column in the archetype index list only sources each rubric cites. Removed: Rossett, Gilbert, Reigeluth and van Merrienboer (from 03), Vogler, Harmon, Kandel, Sousa, Medina, Paivio, Section 508, Webb and Messick (from 02), Scriven, Kirkpatrick, and Stufflebeam.
- Handoff 09 presents the 10-20 minute attention segment as a design rule of thumb, drops the claim that no other judge covers cognitive neuroscience, and cites Dunlosky et al. (2013) in its example where it cited a source it did not list.
- The three-alignments diagram's source line is darker (it was 2.45:1 against its background; it is now about 7:1), and the PNG is re-rendered from the SVG.
- The archetype index no longer opens with a "What's new in v3.1.0" block.
- Archetype 02: Objective Congruence scores the item mapping when objective quality and mapping disagree, and the Coverage Gaps flag can be judged from the objectives when there is no blueprint.
- Archetype 10: Strategy-Assessment Coherence is scored on its own. When instruction and assessment agree with each other but both miss the objective, that dimension stays high and the miss is scored on the two objective links. Before, a judge lowered all three for one fault. The Python judge is now v1.0.1.
- Archetype 08: a linear case study is not by itself a 1 on Decision Points & Branching Quality. The score-1 anchor said "linear story only" while the note under it said to score the characters' decisions; the anchor now agrees with the note. The Python judge is now v1.1.1.
- Six edge cases that drifted in the first live run are settled. `edge_cases_02` good_01 is rewritten as a quiz that earns its label (it had a keyed answer that needed no calculation on a "calculate" objective, untagged items, and half its stated objective untested), and good_02 loses an overlapping score band. The expected scores of `edge_cases_08` good_02 and bad_02, `edge_cases_09` borderline_01, and `edge_cases_10` bad_01 are corrected against the anchors.
- The discipline alignment crosswalk and handoff 10 say plainly that the crosswalk is GUIDE's own discipline-level mapping. When archetype 10 scores another course, Discipline Alignment looks for that course's own competency framework. The crosswalk's coverage notes are corrected to match its table.
- The Python runners default to `claude-sonnet-5-5`. They defaulted to an older model.
- `/pipeline` tells the orchestrator to put an agent's earlier output in the prompt whenever it sends that agent back to revise. In the first full headless build, an agent sent only the fix invented part of its earlier work; a second build confirmed the fix. It also says to re-run a Design specialist whose flags a fail-fast fix removed, after that build left archetype 09 out of its composite. A third run confirmed the re-run.
- Inside the plugin the GUIDE skill is named `framework`, so it reads as `guide-instructional-design:framework` and not as the plugin name twice. The folder is `skills/framework/`, and the agents and `/pipeline` point there. The standalone `.skill` keeps the name `guide-instructional-design`. `build_skill.py` sets the name when it mirrors the skill into the plugin.
- The synthesizer's verdict is held to its four values; in a live run it had returned a fifth. `/pipeline` now states the fail-fast, cap, and verdict rules in the prompts of the gate, synthesizer, and reviser, because an agent could read the rubrics but not `PIPELINE.md`.
- `/pipeline` stops when needs analysis finds training is the wrong fix, passes the reviser and synthesizer the inputs their contracts require, and skips the fail-fast gate in review runs. `PIPELINE.md` and the router and gate agents now name the main conversation as the orchestrator.
- Threshold bands in the archetype index state their lower bounds, so an overall such as 4.47 has a band.
- `STATUS.md`: the Claude directory listing is live (published 2026-11-09).
- The skill's `references/handoff_*.md` are now a **skill edition**, about a fifth smaller. `build_skill.py` drops the sections that serve only the Python judge harness (the judge system prompt, the human prompt template, input-format, calibration, pipeline-integration, and version-history notes) and keeps the JSON output shape as an "Output JSON" section. The complete handoffs in `archetypes/` are unchanged for use with other models and the Python API.
- Scoring guidance that appeared only in a judge prompt is now also in the kept sections of the handoffs: 01's overall weighting and its output JSON, 03's output JSON and "events may be reordered" rule, and small anchor details in 02, 06, 08, 09, and 10.
- Plugin `description` in `plugin.json` uses a colon instead of an em dash.
- `guide-router.md` and `PIPELINE.md` no longer put the agent name guide-formative-eval in inline code, and the pipeline diagram's code block is marked as `text`. The directory's validator read the inline name as a shell `eval` command and warned of a download-and-execute risk. The plugin runs no commands.
- README hero: the title, the three-alignments mark, and the subtitle are about 10% larger.
- README hero: the mark's dots now match the three-alignments diagram (effective in blue at the top, efficient in green at bottom left, engaging in amber at bottom right). Green and amber were swapped.
- README fact badges now open matching content: archetypes goes to the archetype table, dimensions to the list of all 60 dimensions, and the ADDIE pipeline badge to `PIPELINE.md`. Before, they opened the badge image.

### Fixed
- The printable rubric's worked calibration example gave archetype 01 a plain-mean overall of 3.7, against the rubric's own rule. It now shows the weighted 3.6 and says why. Its back-matter reference list gains thirteen works that the archetype sections and the crosswalk cite, and the Dolcos year is corrected there too.
- `GUIDE_Rubric_Document.docx` said "nine archetypes" and "54 evaluation dimensions" in three places. It now says ten and 60.
- Handoff 09 dated Dolcos, LaBar, and Cabeza's *Neuron* paper 2005. It is 2004.
- The agent list in the READMEs and manifests counted the curriculum-alignment gate apart from the 10 specialists, which summed to 14. The gate is one of the 10; there are 13 agents.
- `EVALUATE.md` pointed to a troubleshooting table that handoff 01 does not have.
- Two edge cases stated an overall that was not the mean of their own scores (`edge_cases_02` borderline_01: 3.2, now 3.5; `edge_cases_03` borderline_01: 3.7, now 4.5). The new edge-case check found them.
- The printable rubric's reader objectives promised judge prompts the document does not contain. The objective now points to the repository.

## [3.4.1] - 2026-09-24

### Fixed
- Archetypes 05 (Accessibility), 06 (Formative Evaluation), and 07 (Needs Analysis) asked the judge for a flat JSON object instead of the standard `scores` / `rationale` / `severity_flags` / `improvement_suggestions` format, so their results came back empty through the Python API. Their prompts and handoffs now use the standard format (prompt version 1.1.0). The plugin and skill were not affected.

### Added
- `test_judge_schemas.py`, which checks that every archetype asks for the standard output format.
- `CHANGELOG.md` (this file), backfilled from the GitHub release notes.
- `STATUS.md`: what works, what is open, and what is next, with each item marked verified, tested, or open.
- `CITATION.cff`, which turns on the **Cite this repository** button on GitHub.
- A README hero image in light and dark versions, drawn in code from `docs/art/hero.html`.

### Changed
- Self-evaluation reports moved into `self-evaluations/`. The v3 comparison report is renamed `GUIDE_Self_Evaluation_v3.0.0.md`.
- Every Python file now carries the Apache-2.0 header. Seven modules still had a stale "Proprietary" header from v2.1.0.
- README rewritten for first-time users: badges, numbered install steps, a quick start, and developer material in collapsible sections.

## [3.4.0] - 2026-08-11

### Added
- The three-alignments diagram (Effective, Efficient, Engaging), in the README and the printable rubric.
- A **Design targets** block for each archetype in `GUIDE_Rubric_Document.docx`.

### Changed
- `GUIDE_Rubric_Document.docx` brought back to parity with the live framework: dual-mode note, discipline crosswalk, and an alphabetized References list.
- The professional-standards mapping is now described as aspirational: the standards GUIDE aims to align with, not reviewed or endorsed by IBSTPI, ATD, or ISPI.

No dimension definitions or scoring anchors changed. Self-evaluation composite: 4.0 to 4.4.

## [3.3.0] - 2026-08-09

### Added
- `archetypes/discipline_alignment_crosswalk.md`: maps all 10 archetypes to IBSTPI (2012), the ATD Talent Development Capability Model (2020), and ISPI/HPT's Ten Standards.
- A Professional alignment block in each handoff.

### Changed
- Includes the v3.2.3 changes, which were merged but never released on their own:
  - Every handoff leads with both modes (design and evaluate) and gains a Design targets block.
  - `SKILL.md` and `NOTICE` corrected from "9 archetypes / 54 dimensions" to "10 / 60."
  - Archetype 10's two run modes documented (fail-fast pre-check and full acceptance gate).

Archetype 10 Discipline Alignment rose from 2 to 4 in the self-evaluation.

## [3.2.2] - 2026-06-22

### Fixed
- `plugin.json` declared `repository` as an object, so v3.2.1 failed to install. It is now a string.

## [3.2.1] - 2026-06-22

### Added
- Plugin marketplace (`.claude-plugin/marketplace.json`) so installs receive updates.

## [3.2.0] - 2026-06-21

### Added
- A 13-agent ADDIE pipeline in the plugin: a router, 10 archetype specialists, the curriculum-alignment gate, a synthesizer, and a reviser.
- `guide_pipeline.py` (`ADDIEPipeline`) for batch evaluation, with a mocked end-to-end test in `smoke_test_pipeline.py`.
- `skill/build_skill.py`: `archetypes/handoff_*.md` is now the single source of truth for the skill and plugin.

### Fixed
- Pipeline archetype identifiers now match the registry.
- Smoke test output on Windows (UTF-8).

## [3.1.2] - 2026-05-25

First public release as an installable Claude skill and plugin.

### Added
- Archetype 10, Curriculum Alignment: the synthesis archetype that checks whether objectives, strategies, and assessments agree (introduced in v3.1.0).
- Effective, Efficient, Engaging as the top-level quality outcomes, with Keller's ARCS for engagement (v3.0.2 to v3.0.3).
- Claude skill and plugin packaging (v3.0.1).

### Fixed
- The `SKILL.md` description exceeded the 1024-character limit, which stopped the skill from loading.
- Citations: the three quality outcomes are credited to Merrill (2002), and the alignment mapping to Hirumi, Ratliff and de la Mora (2021) and Hirumi (2025) (v3.1.1).

[Unreleased]: https://github.com/jermn007/GUIDE/compare/v3.5.0...HEAD
[3.5.0]: https://github.com/jermn007/GUIDE/compare/v3.4.1...v3.5.0
[3.4.1]: https://github.com/jermn007/GUIDE/compare/v3.4.0...v3.4.1
[3.4.0]: https://github.com/jermn007/GUIDE/compare/v3.3.0...v3.4.0
[3.3.0]: https://github.com/jermn007/GUIDE/compare/v3.2.2...v3.3.0
[3.2.2]: https://github.com/jermn007/GUIDE/compare/v3.2.1...v3.2.2
[3.2.1]: https://github.com/jermn007/GUIDE/compare/v3.2.0...v3.2.1
[3.2.0]: https://github.com/jermn007/GUIDE/compare/v3.1.2...v3.2.0
[3.1.2]: https://github.com/jermn007/GUIDE/releases/tag/v3.1.2
