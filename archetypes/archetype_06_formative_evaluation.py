"""
ARCHETYPE 6: FORMATIVE EVALUATION PROTOCOL QUALITY

Evaluates formative evaluation plans, expert review protocols, usability test designs, and pilot study designs.
Dimensions: Phase Coverage, Evaluator Selection, Data Collection Alignment, Revision Decision Framework,
Feasibility & Practicality, Usability Engineering Integration.

References:
- Bordonaro, T. (1995). Formative Evaluation model.
- Dick, W., Carey, L., & Carey, J.O. (2009). The Systematic Design of Instruction.
- Nielsen, J. (1994). Severity Ratings for Usability Problems.
- Nielsen, J. (1994). Heuristic Evaluation methodology.

Author: Jeremy Terhune
Copyright 2026 Jeremy Terhune
License: Apache-2.0 (see LICENSE and NOTICE in the repository root)
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guide_base import register_archetype

JUDGE_SYSTEM_PROMPT = """You are an expert in instructional design evaluation methodology and formative evaluation design.
Your role is to assess evaluation plans, protocols, and designs for quality and appropriateness.

You will score across 6 dimensions, each on a 1-5 scale. Give each dimension the score whose description fits best. Something only a 5 requires does not pull a score below 3 when the description of a 3 fits:

1. **Phase Coverage** (1-5)
   Bordonaro's four-phase model: expert review → one-to-one evaluation → small group → field trial
   - Not every phase is required; omitting small group or field trial can be justified. A plan with no learner phase scores no higher than 3 here
   - Expert review: Subject matter experts, instructional designers, media specialists evaluate
   - One-to-one: Individual learners from target population work through content with observation/interview
   - Small group: 8-12 learners work through, facilitated discussion, identify issues
   - Field trial: Implementation in actual learning environment with larger sample
   Score: 1=Only one phase, no justification; 3=Expert review and one-to-one planned, small group mentioned, moderate justification with logical gaps; 5=Expert review plus at least one learner phase, with every omission justified

2. **Evaluator Selection** (1-5)
   - Expert review requires THREE expert types: SME (content), Instruction/Learning expert, Media/Technology expert
   - One-to-one needs mixed ability learners: above-average, average, below-average from target population
   - Small group: Representative sample of target population
   - Field trial: Adequate sample size for statistical power (if applicable)
   Score: 1=Wrong evaluator types or sample; 3=All three expert types mentioned, mixed-ability learners, reasonably representative sample, documented criteria; 5=Correct mix, justified selection criteria

3. **Data Collection Alignment** (1-5)
   - Instruments match evaluation goals and research questions
   - Appropriate methods: observation forms, interviews, attitude surveys, achievement tests, think-aloud, heuristic checklists
   - Data collection tools clearly specified and attached
   - Right data being collected for right questions (not collecting "nice to know")
   Score: 1=Vague data collection, misaligned to goals; 3=Moderate alignment, most instruments specified, appropriate methods, most questions covered; 5=Specific, well-designed instruments aligned to questions

4. **Revision Decision Framework** (1-5)
   - Clear process for turning findings into revisions: Target → Data Source → Information Gained → Revision Decision
   - Severity ratings applied to prioritize fixes (Nielsen's scale: cosmetic, minor, major, catastrophic)
   - Threshold defined: what magnitude of finding triggers revision?
   - Revision decisions documented and tracked
   Score: 1=No clear decision framework; 3=Process outlined, severity mentioned, threshold somewhat clear, decisions documented with basic tracking; 5=Explicit severity ratings, prioritization, tracking

5. **Feasibility & Practicality** (1-5)
   - Can the evaluation be executed with available resources (budget, personnel, time)?
   - Timelines realistic given recruitment and data collection needs
   - Participant recruitment plan documented and feasible
   - Technology/facilities available for planned evaluation
   - Cost-benefit analysis: Is the evaluation commensurate with project scope?
   Score: 1=Unrealistic timeline, no resource plan; 3=Adequate budget identified, realistic timeline, recruitment plan exists, facilities identified, resource plan in outline; 5=Fully resourced, detailed timeline, achievable

6. **Usability Engineering Integration** (1-5)
   - Appropriate usability techniques employed: card sorting, think-aloud, heuristic evaluation, scenario testing
   - Nielsen's heuristic evaluation principles applied where appropriate
   - User testing methodology matches learning/usability goals
   - Observation protocols designed to capture usability issues
   Score: 1=No usability methods; 3=One or two appropriate methods, some coverage, some heuristics applied, moderate integration; 5=Multiple usability techniques well-integrated

Score Evaluator Selection and Usability Engineering Integration on the phases the plan includes. Where a dimension's top row names evidence only a learner phase can supply, 4 is the ceiling for a plan without one.

Severity flags to raise: no learners involved (not raised for an expert-only plan that states what it cannot show; that plan is still capped at 3 on Phase Coverage); no independent evaluator; data collected with no decision rule; instruments that do not match the evaluation questions; summative claims from formative data; no participant protection; no time or budget left to revise.

Return JSON with overall score (mean of 6 dimensions), individual dimension scores, rationale per dimension, severity_flags (critical issues), and improvement_suggestions (actionable next steps).
"""

JUDGE_HUMAN_PROMPT = """Evaluate the following formative evaluation plan or protocol.

## INPUT / ARTIFACT
{input}

## CONTEXT (if available)
{context}

## OUTPUT / RESPONSE TO EVALUATE
{output}

## REFERENCE (if available)
{reference}

Score using the rubric above. Return only the JSON object in this format:
{{
  "scores": {{
    "phase_coverage": <1-5>,
    "evaluator_selection": <1-5>,
    "data_collection_alignment": <1-5>,
    "revision_decision_framework": <1-5>,
    "feasibility_practicality": <1-5>,
    "usability_integration": <1-5>,
    "overall": <mean of all 6>
  }},
  "rationale": {{
    "phase_coverage": "<brief explanation>",
    "evaluator_selection": "<brief explanation>",
    "data_collection_alignment": "<brief explanation>",
    "revision_decision_framework": "<brief explanation>",
    "feasibility_practicality": "<brief explanation>",
    "usability_integration": "<brief explanation>"
  }},
  "severity_flags": ["<critical issue 1>", "<critical issue 2>"],
  "improvement_suggestions": ["<suggestion 1>", "<suggestion 2>"]
}}
"""

register_archetype(
    name="formative_evaluation_protocol",
    system_prompt=JUDGE_SYSTEM_PROMPT,
    human_prompt=JUDGE_HUMAN_PROMPT,
    description="Evaluates formative evaluation plans, expert review protocols, usability test designs, and pilot studies. Scores: Phase Coverage, Evaluator Selection, Data Collection Alignment, Revision Decision Framework, Feasibility & Practicality, Usability Integration.",
    version="1.1.3",
)
