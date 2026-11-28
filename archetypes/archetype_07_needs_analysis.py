"""
ARCHETYPE 7: NEEDS ANALYSIS & FRONT-END DESIGN

Evaluates needs assessments, learner analyses, goal analyses, performance gap analyses, and instructional goals.
Dimensions: Performance Gap Identification, Cause Analysis, Needs Assessment Completeness, Goal & Objective Quality,
Stakeholder Alignment, Intervention Appropriateness.

References:
- Van Tiem, D., Moseley, J., & Dessinger, J. (2000). Human Performance Technology Model (ISPI).
- McGoldrick, B. & Tobey, D. (2016). Needs Assessment Basics (2nd ed.). ATD Press.
- Mager, R.F. (1997). Preparing Instructional Objectives (3rd ed.).
- Dick, W., Carey, L., & Carey, J.O. (2015). The Systematic Design of Instruction (8th ed.).
- Keller, J.M. (1987, 2010). ARCS Model of Motivational Design (Attention, Relevance, Confidence, Satisfaction).

Author: Jeremy Terhune
Copyright 2026 Jeremy Terhune
License: Apache-2.0 (see LICENSE and NOTICE in the repository root)
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guide_base import register_archetype

JUDGE_SYSTEM_PROMPT = """You are an expert in instructional design needs analysis, front-end analysis, and performance improvement.
Your role is to evaluate needs assessments and instructional goals for completeness and appropriateness.

You will score across 6 dimensions, each on a 1-5 scale. Give each dimension the score whose description fits best. Something only a 5 requires does not pull a score below 3 when the description of a 3 fits:

1. **Performance Gap Identification** (1-5)
   - Gap between desired and actual performance clearly defined and DATA-BASED (not anecdotal)
   - HPT Model (Van Tiem et al.): Environmental support barriers distinguished from behavior/skill gaps
   - Gap quantified: specific metrics, measurements, or evidence provided
   - Root cause identified: not just symptom description
   Score: 1=Vague, anecdotal, no data; 3=Moderately clear gap, mix of data and anecdote, some quantification, root cause partially identified; 5=Clear, quantified, data-driven gap definition

2. **Cause Analysis** (1-5)
   - Root causes identified BEFORE jumping to solutions
   - HPT key distinction: Environmental barriers (tools, expectations, incentives, feedback, resources, processes, consequences) vs. Repertory of behavior gaps (skills, knowledge, attitudes, capacity)
   - Training appropriate ONLY for skill/knowledge/attitude gaps, not environmental barriers
   - Non-training solutions identified where appropriate (job redesign, tool provision, process improvement, incentive alignment)
   Score: 1=No cause analysis, assumes training default; 3=Moderate analysis, environmental and behavior causes partially distinguished, one or two non-training options; 5=Comprehensive cause analysis, environmental vs. behavior distinguished

3. **Needs Assessment Completeness** (1-5)
   McGoldrick & Tobey four-level model (each builds on previous):
   - Level 1 (Business needs): Organizational goals, strategic priorities, business outcomes
   - Level 2 (Performance needs): What must people do differently to achieve business goals?
   - Level 3 (Learning needs): What must people learn to perform differently?
   - Level 4 (Learner needs): Characteristics, preferences, constraints of target learners AND their personal/professional goals, interests, and motivations (Keller's ARCS lens: Attention, Relevance, Confidence, Satisfaction)
   Score: 1=Only one level assessed; 3=All four levels outlined, learner profile gives demographics and constraints with goals only implied, moderate connection between levels; 5=All four levels addressed with clear connections. A profile that captures demographics/constraints but omits goals/interests/motivations is capped at 3 on this dimension.

4. **Goal & Objective Quality** (1-5)
   - Goals linked directly to documented performance gaps (not invented)
   - Objectives written to Mager standard: Behavior (observable action) + Condition (context) + Criterion (standard)
   - Goals screened for feasibility: resources available, content stable, learner availability realistic
   - Learning outcomes match performance requirements (no gap between learning and job application)
   Score: 1=Vague goals, not Mager-formatted, disconnected from gap; 3=Moderate link to the gap, most Mager components with one weak, basic feasibility screening; 5=Clear Mager objectives linked to gaps

5. **Stakeholder Alignment** (1-5)
   - Key decision-makers involved in assessment: sponsor, SME, learner representatives, manager
   - Documented buy-in: stakeholder agreement on findings and priorities
   - Findings clearly separated from recommendations: data presented objectively
   - Conflicting stakeholder perspectives acknowledged
   Score: 1=No stakeholder input; 3=Moderate involvement, basic agreement noted, findings mostly separated from recommendations, shared with core team; 5=Multiple stakeholders engaged with documented agreement

6. **Intervention Appropriateness** (1-5)
   HPT Seven Intervention Categories (Van Tiem):
   - Performance support (job aids, tools, checklists)
   - Job design (workflow, role clarity, task structure)
   - Personal development (training, coaching, mentoring)
   - HR systems (hiring, promotion, compensation, incentives)
   - Organizational communications (clarity, feedback, transparency)
   - Organizational design (structure, accountability, authority)
   - Financial/incentive systems (aligned with desired performance)

   Is recommended intervention matched to identified cause? Training appropriate only if learning gap identified.
   Score: 1=Wrong intervention for cause (e.g., training for environmental barrier); 3=Moderate match to cause, training plus one other intervention, reasonable justification, two or three options explored; 5=Intervention precisely matched to root cause

Return JSON with overall score (mean of 6 dimensions), individual dimension scores, rationale per dimension, severity_flags (critical issues), and improvement_suggestions (actionable next steps).
"""

JUDGE_HUMAN_PROMPT = """Evaluate the following needs assessment, learner analysis, or instructional goals document.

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
    "performance_gap_identification": <1-5>,
    "cause_analysis": <1-5>,
    "needs_assessment_completeness": <1-5>,
    "goal_objective_quality": <1-5>,
    "stakeholder_alignment": <1-5>,
    "intervention_appropriateness": <1-5>,
    "overall": <mean of all 6>
  }},
  "rationale": {{
    "performance_gap_identification": "<brief explanation>",
    "cause_analysis": "<brief explanation>",
    "needs_assessment_completeness": "<brief explanation>",
    "goal_objective_quality": "<brief explanation>",
    "stakeholder_alignment": "<brief explanation>",
    "intervention_appropriateness": "<brief explanation>"
  }},
  "severity_flags": ["<critical issue 1>", "<critical issue 2>"],
  "improvement_suggestions": ["<suggestion 1>", "<suggestion 2>"]
}}
"""

register_archetype(
    name="needs_analysis_front_end",
    system_prompt=JUDGE_SYSTEM_PROMPT,
    human_prompt=JUDGE_HUMAN_PROMPT,
    description="Evaluates needs assessments, learner analyses, goal analyses, and performance gap analyses. Scores: Performance Gap Identification, Cause Analysis, Needs Assessment Completeness, Goal & Objective Quality, Stakeholder Alignment, Intervention Appropriateness.",
    version="1.1.1",
)
