# GUIDE Framework - Self-Evaluation v3.6.0

## The framework as released, scored against the rubrics as they are written today

**Date:** November 29, 2026
**Method:** One pass, made after the release, against `main` at the v3.6.0 tag (commit 7804ac7). Each applicable archetype's anchors were taken from the current `archetypes/handoff_NN_*.md`. The v3.5.0 score for each dimension was the starting point; a score was kept only where its evidence was checked and still holds, and was tested against the anchor above and below wherever v3.6.0 touched its evidence.
**Purpose:** Re-score after archetype 11 (Summative Evaluation & Learning Transfer), the rewrite of the edge cases so the judge is sent the artifact itself, the rubric clarifications in archetypes 02, 03, 06 and 08, the citation read, and the change that computes every overall from its dimension scores.

---

## How far to trust this pass

The v3.5.0 self-evaluation ran seven passes, and each pass changed the release. This one is weaker in three ways, and a reader should weigh the scores accordingly.

1. **One pass, after release.** Nothing it found was fixed before the tag. The two defects it found are listed under Remaining Gaps and are in the released files.
2. **Not independent.** It was written in the same working session that reviewed the two release pull requests and made the review fixes, by the same reviewer. That reviewer wrote one of the two defects found here.
3. **Not every dimension was re-read from nothing.** Eighteen of the 42 dimensions were re-read against the anchor with fresh evidence, because v3.6.0 changed what they rest on. For the other 24 the v3.5.0 evidence was checked for still being present (counts, the printable rubric's figures, tables and headings, the practice page, the scenarios) and the score was held. The tables below mark which is which.

What was checked directly: the offline checks (all five pass on the tagged commit), the printable rubric opened and searched (66 tables, all with a header row; 4 figures, all with alt text; headings; the back-matter reference list), a search for stale counts, every result file cited below re-computed from its rows, and the plugin agent files read against the Python pipeline.

---

## A note on the artifact being evaluated

As in v3.5.0, both shipped surfaces are scored together: the living framework (the eleven canonical handoffs, the skill and its plugin mirror, the four plugin skills and fourteen agents, `README.md`, `STATUS.md`, `docs/practice.md`) and the printable `GUIDE_Rubric_Document.docx` (stamped 3.6.0). **Where the two differ, the weaker one sets the score** for dimensions about accuracy, consistency, accessibility, and load.

Conventions are unchanged: six archetypes apply to GUIDE itself (01, 02, 03, 04, 05, 09); archetype 10 is scored and reported separately; 06, 07, and 08 score artifact types GUIDE is not and are N/A.

**Archetype 11 is N/A, and that is itself a finding.** Archetype 11 scores a measurement plan or an impact report. GUIDE has neither for itself: nothing says in advance how GUIDE will be judged once people use it, and no evidence has been gathered on whether its users score more consistently, design better instruction, or change anything in their work. Under archetype 11's own rule, a missing plan is a finding and not a score, and the router would mark a plan as expected for a programme of this size. So the composite is unchanged, and the finding stands: GUIDE has no measurement plan. This self-evaluation judges the design on paper. It is not evidence that GUIDE works.

---

## What changed v3.5.0 -> v3.6.0

1. **Archetype 11**, Summative Evaluation & Learning Transfer: six dimensions, a Python judge, 8 edge cases (two built to tempt a judge), a 14th agent, and two modes. A measurement plan is scored before launch and counts toward the composite; an impact report is scored after launch and gets a separate evidence verdict that never moves the composite. GUIDE now has 11 archetypes and 66 dimensions, and every surface says so (a search for the old counts found none outside the changelog and history).
2. **Citations read.** Every source archetype 11 cites was read in the published text or in the cited part, and `docs/archetype_11_evidence_and_decisions.md` records how far. Dick, Carey & Carey and Kubiszyn & Borich are cited in the editions that were read. Three rubric changes came out of the reading.
3. **Edge cases hold the artifact.** The cases of archetypes 05 to 09, and the `reference` fields and several artifacts in 02, 03, 04 and 10, told the judge the verdict. They now hold the artifact as its author would have written it, with the critique moved to fields that are not sent.
4. **A reference judge and repeated scoring.** Claude Sonnet 5.5 is the reference judge. All 76 cases were scored three times on it; fourteen cases outside tolerance were settled against the rubric rows, twelve by correcting the artifact so that it earns its scores, and twelve expected scores were corrected where the rows did not support them.
5. **Rubric clarifications.** Archetype 02 separates a skewed blueprint from a missing one. Archetype 03 limits what pacing can lower. Archetype 06 caps a plan with no learner phase. Archetype 08 gained rules on audience fit, decision points and transfer. Every judge score line now describes a 3.
6. **Overalls computed.** `guide_pipeline.py` and `run_edge_cases.py` take every archetype's overall from its own dimension scores, with archetype 10's cap as a ceiling, through one function in `guide_base.py`.
7. **Live runs for archetype 11** (recorded in `STATUS.md`): three `/pipeline` reviews, a combined run, a cap check, design mode in a full build, and a failing course with the revision loop. Archetype 11 met every check; the open problems those runs found are in the orchestrator.
8. **Closed since the v3.5.0 pass, before v3.6.0.** A second full build on 2026-11-13 used all 13 agents, ran the story and adult-learning agents in design mode, and gave every revised agent its earlier output. That closes the orphan v3.5.0 named under 10 Coverage Completeness.

---

## Result

**No dimension score moved.** The composite is **4.4** on the six applicable archetypes and **4.4** with archetype 10 (159/36 = 4.42 and 183/42 = 4.36), the same as v3.5.0 to two decimals.

That is not the same as nothing having changed. Seven dimensions were tested against the anchor for the next score up and held, each because a named gap closed and a different one was found beside it. One (09 Theory-Practice Grounding) was tested against the score below and held on firmer evidence than it had at v3.5.0. The tables say which.

The release made the framework larger and its validation more honest. It did not make it score higher, for three reasons that recur below: the practice page, the diagrams and the accessibility testing were not extended to match the growth; the cleaner validation showed that some of the v3.5.0 agreement had been led by the cases themselves; and the release introduced one inconsistency between its two surfaces.

---

## Archetype 01: Adult Learning Communication

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| Adult Learning Alignment | 5 | 5 | 0 | held | The one-question-at-a-time interview, the working assumptions, and the plain statement when the cause is environmental are unchanged in `build`. Archetype 11 extends the same stance past launch: its design verdict says it "judges the design on paper" and "is not evidence that the course worked". |
| Cognitive Load Management | 4 | 4 | 0 | re-read | The skill run is as lean as before. The print edition grew by an eleventh section, and `STATUS.md` has become hard to read: single rows run to several thousand characters and mix a decision, three runs and a list of open items. Still a 4, and closer to the line than at v3.5.0. |
| Instructional Clarity & Signaling | 5 | 5 | 0 | held | The numbered steps and "Done when" lists are unchanged. Archetype 11's two verdicts are worded separately on purpose, so that neither can be read as the other. |
| Accuracy & Grounding | 4 | 4 | 0 | re-read | The grounding is stronger than it has ever been: no cited source in archetype 11 is unread, editions match what was read, and a cited term that its book does not use was reassigned. The four imprecisions v3.5.0 listed were fixed. Held at 4, because this pass found three new ones. (1) The README's "Latest" line and the changelog say every overall is computed from its dimension scores. That is true of the Python pipeline and the edge-case runner. The plugin's synthesizer agent still says to take overalls "as provided (do not re-mean; trust the specialists)", so a plugin user gets the old behaviour. (2) The print edition's back-matter References list omits the main sources its own archetype 11 section cites: Kirkpatrick & Kirkpatrick, Thalheimer, Brinkerhoff, Phillips & Phillips, and Shadish, Cook & Campbell. The section carries its own list, so nothing is untraceable; this is the gap v3.5.0 closed, reopened for the new archetype. (3) A review on release day found three figures in `STATUS.md` and the changelog that disagreed with their result files. They were corrected, and no independent read has followed. "Accurate overall; minor imprecision" is the anchor for 4. |
| Accessibility & Inclusive Communication | 4 | 4 | 0 | held | Unchanged. Handoff 11 is written in plainer language than most ("did people learn it, do they use it on the job, and did it change anything"), and the handoffs as a set still assume instructional-design vocabulary. |
| Personalization & Engagement | 4 | 4 | 0 | held | Unchanged. |

**Archetype 01 Mean: 4.3 -> 4.3 (0)** (26/6 = 4.33, a plain mean, as in every prior self-evaluation)

---

## Archetype 02: Assessment Design

GUIDE is read here as an assessment instrument: its dimensions and anchors are the items, and what each dimension says it measures is the objective.

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| Bloom's Alignment | 5 | 5 | 0 | held | The dimensions still ask for the judgment their definitions call for. Archetype 11's six dimensions do the same. |
| Objective Congruence | 5 | 5 | 0 | re-read | Every surface states 11 archetypes, 66 dimensions and 14 agents; a search found no stale count outside the changelog and the history. The six keys of archetype 11 are identical in its rubric, judge, agent and edge cases, and `build_skill.py` fails if an agent's keys drift. |
| Item Construction Quality | 4 | 4 | 0 | re-read | Better: every judge score line now describes a 3, and four rubric questions that two readers answered differently now have written answers. Held at 4 because the mid-range anchors still lean on "mostly" and "generally" (they appear 8 to 12 times each in handoffs 02, 04, 05, 08 and 09). |
| Validity Evidence | 5 | 5 | 0 | re-read | The index and the coverage matrix now cover eleven archetypes, and a test counts the 66. Archetype 11 has an evidence table that maps each dimension's claim to a source and says how far the source was read, which is content-validity evidence the other ten do not have in that form. |
| Reliability Considerations | 4 | 4 | 0 | re-read | The evidence changed more here than anywhere, in both directions. For: cases are now scored three times each on a named reference judge, which is what v3.5.0 asked for, and run-to-run spread is visible. On the latest runs, 70, 72 and 70 of 76 cases were within tolerance across all archetypes, and 36, 34 and 35 of 36 on archetypes 03 and 05 to 09 after the last fixes; no bad case scored above a good one. Against: the rewrite showed that part of the v3.5.0 agreement was led, because many cases told the judge the answer. The judge model matters more than the prompt: the same 68 cases that scored 66 within tolerance on one model scored 48 on the reference judge before settlement, and the reference judge still reads about 0.3 below the expected scores on average. Most of the settlement changed the artifact or the expected score after seeing the judge, which is sound when checked against the rows and is weaker than a prediction. And the two surfaces now take an overall differently (see 01 Accuracy). No human rater has scored a case. Held at 4 ("good rubric clarity") on the same test as before: two scorers would not yet apply the descriptors the same way often enough for a 5. |
| Inclusivity & Fairness | 5 | 5 | 0 | held | Unchanged. The archetype 06 clarification is a fairness gain of the same kind as v3.5.0's sample rule: an expert-only plan that says what it cannot show is capped, not flagged. |

**Archetype 02 Mean: 4.7 -> 4.7 (0)**

---

## Archetype 03: Instructional Sequencing

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| Gagne's Nine Events Coverage | 4 | 4 | 0 | held | Unchanged: eight events are clear and recall of prior learning is still only implied. |
| Learning Domain Alignment | 4 | 4 | 0 | held | Unchanged: no surface names the domain. |
| Sequencing Logic | 5 | 5 | 0 | held | Unchanged. Archetype 11 is placed where it belongs in the order: the plan in the Evaluate phase beside 06, the report after launch. |
| Scaffolding & Gradual Release | 5 | 5 | 0 | held | Unchanged. |
| Practice & Feedback Integration | 4 | 4 | 0 | re-read | The practice page is unchanged while the framework grew, so its share fell: it practices 10 of 66 dimensions in 3 of 11 archetypes, and there is no exercise for the new archetype. Still a 4 on the anchor; the gap to 5 widened. |
| Transfer & Retention Design | 5 | 5 | 0 | held | The review schedule is unchanged and still meets the anchor's three terms. |

**Archetype 03 Mean: 4.5 -> 4.5 (0)**

---

## Archetype 04: Multimedia Design

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| Multimedia Principle Compliance | 4 | 4 | 0 | re-read | Four instructional diagrams, each beside the text it explains; the ADDIE map was redrawn for eleven archetypes. No figure was added for archetype 11, whose outcome chain and two verdicts are the kind of structure a diagram carries well. The archetype sections of the print edition still contain one figure. |
| Extraneous Load Reduction | 5 | 5 | 0 | held | Unchanged in the skill and the print edition. The edge-case rewrite removed a different kind of extraneous material, from what the judge is sent. |
| Intrinsic Load Management | 5 | 5 | 0 | held | Unchanged: one mode file and one handoff at a time. |
| Generative Processing Support | 4 | 4 | 0 | held | Unchanged. |
| Interactivity & Learner Control | 4 | 4 | 0 | re-read | Two of the three reasons v3.5.0 gave for holding are gone: the second full build ran the adult-learning and story agents in design mode, and the revision fix has run live with every revised agent given its earlier output. Held at 4 on the third reason, which is unchanged, and on a new one. A build still runs for 20 to 30 minutes with no point to pause or steer. And the archetype 11 live runs found the orchestrator not honouring its own instructions in four places `STATUS.md` lists as open (the gate given abridged scorecards and no artifact text; flags ranked without naming the ones left out; the reviser using evaluate mode for steps that change an artifact; a revision scheduled on a `redesign` verdict). |
| Visual Design & Information Architecture | 4 | 4 | 0 | re-read | All 66 tables mark a header row and the contents are a real Word field. The v3.5.0 reasons stand: the contents list two heading levels, so the 66 dimensions are not in it, and the generated sections follow more than one layout. |

**Archetype 04 Mean: 4.3 -> 4.3 (0)**

---

## Archetype 05: Accessibility

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| Perceivable | 4 | 4 | 0 | re-read | All four figures in the print edition have alt text that restates the content, including the redrawn ADDIE map. The text-drawn flow in `PIPELINE.md` still has no prose alternative. |
| Operable | 4 | 4 | 0 | held | Unchanged. |
| Understandable | 4 | 4 | 0 | held | Unchanged. |
| Robust | 4 | 4 | 0 | re-read | The one screen-reader reading on record is of the v3.5.0 print edition. The v3.6.0 edition has a new section and a regenerated matrix and has not been read with any assistive technology. The structure checks pass, so the score holds; the evidence is one release old. |
| UDL Integration | 4 | 4 | 0 | held | Unchanged. |
| Remediation Feasibility | 5 | 5 | 0 | held | Unchanged. |

**Archetype 05 Mean: 4.2 -> 4.2 (0)**

---

## Archetype 09: Cognitive Neuroscience

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| 5E Model Alignment | 5 | 5 | 0 | held | Unchanged; it still rests on one short practice page. |
| Memory System Optimization | 5 | 5 | 0 | held | Unchanged. |
| Attention Management | 4 | 4 | 0 | held | Unchanged. |
| Emotional Engagement for Encoding | 4 | 4 | 0 | re-read | Handoff 11 opens with its own "When this is skipped" scenario, labelled as illustrative, so all eleven have one. The v3.5.0 limits stand: one paragraph per section, and no reader has been asked whether they land. |
| Synaptic Strengthening Factors | 4 | 4 | 0 | held | Unchanged. |
| Theory-Practice Grounding | 5 | 5 | 0 | re-read | Tested against the 4 and held, on different evidence. The anchor asks for theory that is explicit, traceable to design decisions, and validated. The theory side is stronger: the archetype 11 sources were read, and where the reading disagreed with the rubric the rubric changed (the Success Case Method is no longer a form of comparison; no return-on-investment figure without an isolation step). The validation side is more honest. The v3.5.0 figure of 66 and 62 of 68 was partly led, because many cases stated their verdict. With the verdict removed and three rounds per case on a stricter judge, 70 to 72 of 76 cases are within tolerance and no bad case ranks above a good one. That is a better test, passed by a smaller margin. The caveats are the ones under 02 Reliability, and they are why this is a 5 without much to spare. |

**Archetype 09 Mean: 4.5 -> 4.5 (0)**

---

## Archetype 10: Curriculum Alignment (Self-Application)

Objectives are what GUIDE says it does. Strategies are the handoffs, the skill procedures, the commands, and the agents. Assessments are the edge cases, the judge output schemas, the "Done when" lists, and the repository's tests.

| Dimension | v3.5.0 | v3.6.0 | Delta | Read | Rationale |
|-----------|--------|--------|-------|------|-----------|
| Objective <-> Strategy Coherence | 4 | 4 | 0 | held | Archetype 11 closes a gap between what GUIDE said it covered ("the ADDIE lifecycle") and what it did (it stopped at release). The older unevenness stands. |
| Strategy <-> Assessment Coherence | 4 | 4 | 0 | re-read | The cases now test what the judges are asked to do, which is to find the fault and not to agree with a stated one. Held at 4: on the latest runs two cases are still outside tolerance in at least one round and three are inside by 0.1 or less, depth is uneven (10 cases each for 01 and 02, 8 for 11, 6 for the rest), and the cases come in three field layouts, which is how the runner came to send some artifacts twice until release day. |
| Objective <-> Assessment Coherence | 4 | 4 | 0 | re-read | The v3.5.0 near-miss (the stated tolerance) is closed. Held at 4 on a new one of the same size: the criterion for an overall is "the mean of the dimension scores" in the Python pipeline, the runner and the changelog, and "as provided" in the plugin synthesizer. |
| Coverage Completeness | 4 | 4 | 0 | re-read | The orphan v3.5.0 named is closed (item 8 above), and the 14th agent has run live in both modes. Tested against the 5 and held: the four orchestrator behaviours listed under 04 Interactivity are specified and not honoured, and the computed-overall rule has a test in Python and no counterpart in the plugin. One minor orphan, a different one. |
| Vertical Alignment | 4 | 4 | 0 | re-read | Handoffs 02, 03, 06, 07 and 10 each gained a sentence on how they relate to archetype 11, and 03 and 11 now say which of them owns transfer. Other archetype-to-archetype pairings are still left to the index table. |
| Discipline Alignment | 4 | 4 | 0 | held | The crosswalk gained a row for archetype 11. Still self-published and unendorsed. |

**Archetype 10 Mean: 4.0 -> 4.0 (0)**

Cap rule: Objective <-> Assessment Coherence is 4, so the cap at 3.0 (which applies at 1 or 2) does not apply.

---

## COMPOSITE SCORE COMPARISON

| Archetype | v3.4.0 (docx) | v3.5.0 (living + docx) | v3.6.0 (living + docx) | v3.5.0 -> v3.6.0 |
|-----------|---------------|------------------------|------------------------|------------------|
| 01 - Adult Learning Communication | 4.5 | 4.3 | **4.3** | 0 |
| 02 - Assessment Design | 4.7 | 4.7 | **4.7** | 0 |
| 03 - Instructional Sequencing | 4.3 | 4.5 | **4.5** | 0 |
| 04 - Multimedia Design | 4.3 | 4.3 | **4.3** | 0 |
| 05 - Accessibility | 4.2 | 4.2 | **4.2** | 0 |
| 09 - Cognitive Neuroscience | 4.2 | 4.5 | **4.5** | 0 |
| 10 - Curriculum Alignment | 4.2 | 4.0 | **4.0** | 0 |

**Composite Mean (applicable 6: 01, 02, 03, 04, 05, 09):** 4.4 (v3.4.0) -> 4.4 (v3.5.0) -> **4.4** (v3.6.0)
**Composite Mean (all 7 applicable, including 10):** 4.3 -> 4.4 -> **4.4**

Computed as before: the mean of all dimension scores, 159/36 = 4.42 for the six archetypes and 183/42 = 4.36 with archetype 10. By GUIDE's own bands, 4.42 is "light revision; ship with documented gaps". This file is that documentation.

Evidence verdict (archetype 11): none. There is no impact report and no measurement plan for GUIDE itself.

---

## REMAINING GAPS (recommendations)

In order of how much they matter and how little they cost.

**Found in this pass and present in the released files:**

**Fixed after this pass, not re-scored.** Items 1 and 2 were corrected on 2026-11-29, after the v3.6.0 tag, so the tagged release still has both. The synthesizer agent now computes each overall from its dimension scores, with the same two exceptions as the Python pipeline; that wording has not been run live. The back-matter list is now built to include every entry in handoff 11's own reference list, and the rebuild found one more thing: the list still carried the 8th edition of Dick, Carey & Carey and the 10th of Kubiszyn & Borich, and the front matter cited the former twice, after the release had moved every archetype to the editions that were read. Those are corrected too. The scores above were not raised for these fixes, because no independent re-read followed them.

1. **Make the plugin synthesizer compute overalls.** `guide-synthesizer.md` says to take each archetype's overall "as provided (do not re-mean; trust the specialists)" and to take an impact report's overall "as given". The Python pipeline computes both from the dimension scores. Change the agent to match, or say in the README and changelog that the rule applies to the Python pipeline only. This closes the near-miss on 10 Objective <-> Assessment Coherence and one of three items under 01 Accuracy & Grounding.
2. **Add archetype 11's sources to the print edition's back-matter References list.** Generating that list from the handoffs' own lists, as v3.5.0 recommended, would have prevented this.

**Carried from v3.5.0, unchanged or larger:**

3. **A human rater on the edge cases.** Repeated scoring on a reference judge is done. Every expected score is still the author's, most of the settlement followed the judge, and the reference judge reads about 0.3 low. A second person scoring even twenty cases blind is the path to 5 on 02 Reliability Considerations.
4. **A second assistive technology, on the v3.6.0 print edition.** The one reading on record is of the previous edition.
5. **Widen the practice page.** It covers 10 of 66 dimensions in 3 of 11 archetypes. An exercise for archetype 11 (a completion dashboard presented as proof of impact is already an edge case) would be the natural first addition.
6. **A figure for archetype 11**, and figures inside the archetype sections of the print edition.
7. **Fix the four orchestrator behaviours** the archetype 11 live runs left open, and add a point where a build can be paused or steered.
8. **One layout for the edge cases.** Three field layouts are in use, and the difference between them caused a defect that reached release day.
9. **Shorten `STATUS.md`.** Move run logs into `self-evaluations/` and leave one line per item with a link.
10. **Owner-validated discipline mappings** (10 Discipline Alignment 4 -> 5).

**New, from applying archetype 11 to GUIDE:**

11. **Write a measurement plan for GUIDE.** Say in advance what would count as evidence that GUIDE works: for example, whether two people using the rubric agree more than two people without it, whether artifacts revised after a GUIDE review score higher with a blind human rater, and whether users still use it a month after installing. Until then the evidence verdict is "none", and the 4.4 above describes a design.

---

## SUMMARY

v3.6.0 adds an eleventh archetype for what happens after launch, reads the sources it cites, rewrites the edge cases so that a judge has to find the fault instead of agreeing with a stated one, and computes every overall from its dimension scores.

Scored against the rubrics as they are written today, with both shipped surfaces in scope, the framework comes out at **4.4** on the six applicable archetypes and **4.4** with archetype 10 (4.42 and 4.36; 159/36 and 183/42). No dimension moved from v3.5.0.

The flat score is an honest result and not a neutral one. The release's main work was on validity: it found that part of the earlier agreement between judge and expected score had been led by the cases, removed the leading, and re-ran. The scores that rest on that evidence held, on a harder test and by a smaller margin. Seven dimensions were close to moving up and did not, because the practice page, the diagrams and the accessibility testing stayed where they were while the framework grew, and because the release left the plugin and the Python pipeline disagreeing about how an overall is taken.

This pass is weaker than the seven-pass evaluation of v3.5.0: one pass, after the tag, by the reviewer who made the release-day fixes. It found two defects that are in the released files. And applying the new archetype to GUIDE itself returns its plainest finding: GUIDE has no measurement plan, so nothing here says whether it works for the people who use it.
