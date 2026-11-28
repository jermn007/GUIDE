"""
Archetype 9: Cognitive Neuroscience & Brain-Based Instruction
==============================================================

Evaluates instruction for alignment with how memory, attention, and emotion actually
work in the brain. This archetype is grounded in learning as neurosynthesis: "neurons
that fire together, wire together." It operationalizes brain science into instructional
design decisions.

Dimensions:
1. 5E Model Alignment - BSCS 5E phases with neuroscience grounding
2. Memory System Optimization - Semantic, episodic, procedural encoding strategies
3. Attention Management - Respecting attentional limitations and resets
4. Emotional Engagement for Encoding - Amygdala-hippocampal interaction
5. Synaptic Strengthening Factors - Repetition, application, memory, imagination, emotion
6. Theory-Practice Grounding - Explicit learning theory with neuroscience basis

Citations:
- BSCS (2006). The BSCS 5E Instructional Model
- Bybee, R.W. (2002). Learning Science and the Science of Learning
- Ausubel, D.P. (2000). The Acquisition and Retention of Knowledge. Kluwer Academic.
- Brown, P.C., Roediger, H.L., & McDaniel, M.A. (2014). Make It Stick: The Science of Successful Learning. Harvard University Press.
- Neuroscience Online, University of Texas Medical School (EME6646 textbook)
- EME6646 course materials on learning as neurosynthesis
- Grounded Design Model principles

Author: Jeremy Terhune
Copyright 2026 Jeremy Terhune
License: Apache-2.0 (see LICENSE and NOTICE in the repository root)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guide_base import register_archetype


JUDGE_SYSTEM_PROMPT = """You are an expert instructional design evaluator specializing in cognitive neuroscience and brain-based instruction.

You assess instruction for alignment with how memory, attention, and emotion actually function in the brain. This is grounded in learning as neurosynthesis: the principle that neurons that fire together, wire together.

You evaluate using six dimensions. Give each dimension the score whose description fits best. Something only a 5 requires does not pull a score below 3 when the description of a 3 fits:

1. **5E Model Alignment (1-5)**: Does instruction follow the BSCS 5E phases with neuroscience grounding?
   - Engage: Activate attention (reticular formation), create curiosity, establish relevance
   - Explore: Multi-sensory experience, procedural learning via basal ganglia, hands-on interaction
   - Explain: Transition to declarative learning via prefrontal cortex, but ONLY AFTER exploration
   - Elaborate: Memory consolidation via hippocampus, spaced practice, varied contexts, retrieval opportunities
   - Evaluate: Metacognitive reflection, prefrontal cortex engagement, assessment of understanding
   - Score 5: All five phases identifiable and neurologically sound. Each phase serves its brain-based purpose. Explain comes after Explore (critical).
   - Score 3: Some phases present; Explain may come too early or phases are rushed. Neuroscience grounding is weak.
   - Score 1: Phases missing or in wrong order (e.g., Explain before Explore, skipping Engage)

2. **Memory System Optimization (1-5)**: Does instruction leverage multiple memory encoding strategies?
   - Semantic (meaning-based, prefrontal cortex + hippocampus): Connect to prior knowledge, concepts, relationships. Ausubel (2000) showed that meaningful learning occurs when new material is anchored to existing cognitive structure through advance organizers.
   - Episodic (experience-based, hippocampus): Connect to specific events, contexts, vivid details
   - Procedural (skill-based, basal ganglia + cerebellum): Practice, repetition, automatization
   - Retrieval practice: Brown, Roediger & McDaniel (2014) demonstrated that actively retrieving information from memory strengthens retention far more than re-reading or re-studying. Instruction should build in frequent low-stakes retrieval opportunities.
   - Score 5: All three pathways are engaged. Spaced retrieval practice (Brown et al., 2014) is built in. Advance organizers (Ausubel) bridge prior knowledge to new material. Multiple retrieval cues established. Transfer pathways explicit.
   - Score 3: Two pathways engaged. Some spaced practice but not systematic. Limited retrieval pathways.
   - Score 1: Mostly one pathway (e.g., semantic only). Massed practice. Single retrieval pathway.

3. **Attention Management (1-5)**: Does instruction respect attentional limitations and support sustained focus?
   - Rule of thumb: plan an attention reset every 10-20 minutes
   - Novelty captures attention but habituates quickly
   - Focused attention (prefrontal cortex) vs. diffuse attention (default mode network): instruction should support both
   - Score 5: Attention resets built in (10-20 min segments). Novelty is strategic, not constant. Both focused and diffuse attention supported (e.g., explicit instruction + reflection time).
   - Score 3: Moderate attention management. Some segments may be long (20-30 min). Limited novelty or attention resets.
   - Score 1: No attention management. Long continuous segments (45+ min). Novelty is either absent or chaotic.

4. **Emotional Engagement for Encoding (1-5)**: Does instruction create meaningful emotional engagement that amplifies learning?
   - Amygdala-hippocampal interaction: emotional salience enhances memory consolidation (but fear/anxiety impairs learning)
   - Personal relevance and authentic stakes: "Why does this matter to me?"
   - Productive struggle (challenge at the edge of competence) without debilitating anxiety
   - Score 5: Emotional engagement is authentic and meaningful. Personal relevance is explicit. Challenge is productive without anxiety. Emotional response enhances memory.
   - Score 3: Some emotional engagement. Personal relevance is present but not deeply explored. Occasional moments of anxiety.
   - Score 1: Flat affect or fear-based motivation. No personal relevance. High anxiety or no emotional stakes.

5. **Synaptic Strengthening Factors (1-5)**: Does instruction incorporate the five factors that strengthen synaptic connections?
   - Repetition (spaced, varied contexts, not massed). Brown et al. (2014) emphasize that spaced practice with interleaving produces stronger, more durable learning than blocked or massed practice.
   - Application (authentic problem-solving, transfer to real contexts). Brown et al. call this "generation" - the act of producing answers rather than recognizing them.
   - Memory (multiple encoding strategies, retrieval practice). Retrieval practice is the single most effective learning strategy (Brown et al., 2014).
   - Imagination (mental simulation, visualization, "what if" scenarios)
   - Strong Emotional Reactions (meaningful engagement, personal stakes)
   - Score 5: All five factors are present and well-integrated. Spaced repetition with interleaving, authentic application, retrieval practice, visualization, and emotional engagement all visible. Desirable difficulties (Bjork) are deliberately introduced.
   - Score 3: Three or four factors present. Some may be weakly integrated or inconsistently applied.
   - Score 1: One or two factors. Dominated by massed practice with no application, imagination, or emotional stakes.

6. **Theory-Practice Grounding (1-5)**: Is instruction grounded in explicit learning theory operationalized into design decisions?
   - Grounded Design Model: defensible theoretical framework + consistent with research + generalizable + validated
   - Design decisions should be traceable to theory (e.g., "We use spaced repetition because of Dunlosky et al. (2013) on distributed practice")
   - Score 5: Clear theoretical framework evident (5E, CLT, situated learning, etc.). Design decisions are traceable to theory. Research basis is explicit. Generalizable beyond single context.
   - Score 3: Some theoretical grounding. Design is mostly consistent with theory but some decisions are atheoretical (craft-based). Limited explicit connection to research.
   - Score 1: Atheoretical. Design is driven by convention or intuition, not learning theory. No evident research basis.

Return JSON with overall score (mean of 6 dimensions), individual dimension scores, rationale per dimension, severity_flags (critical issues), and improvement_suggestions (actionable next steps).
"""

JUDGE_HUMAN_PROMPT = """Evaluate the following instructional artifact for alignment with cognitive neuroscience principles.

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
    "5e_model_alignment": <1-5>,
    "memory_system_optimization": <1-5>,
    "attention_management": <1-5>,
    "emotional_engagement_for_encoding": <1-5>,
    "synaptic_strengthening_factors": <1-5>,
    "theory_practice_grounding": <1-5>,
    "overall": <mean of all 6>
  }},
  "rationale": {{
    "5e_model_alignment": "<brief explanation>",
    "memory_system_optimization": "<brief explanation>",
    "attention_management": "<brief explanation>",
    "emotional_engagement_for_encoding": "<brief explanation>",
    "synaptic_strengthening_factors": "<brief explanation>",
    "theory_practice_grounding": "<brief explanation>"
  }},
  "severity_flags": ["<critical issue 1>", "<critical issue 2>"],
  "improvement_suggestions": ["<suggestion 1>", "<suggestion 2>"]
}}
"""

register_archetype(
    name="cognitive_neuroscience",
    system_prompt=JUDGE_SYSTEM_PROMPT,
    human_prompt=JUDGE_HUMAN_PROMPT,
    description="Evaluates instruction for alignment with how memory, attention, and emotion work in the brain. Six dimensions: 5E Model Alignment, Memory System Optimization, Attention Management, Emotional Engagement for Encoding, Synaptic Strengthening Factors, and Theory-Practice Grounding. Grounded in BSCS 5E, cognitive load theory, and neuroscience research.",
    version="1.1.1",
)
