# GUIDE - pointers for agents

GUIDE is a rubric framework: Markdown rubrics, Python judges, edge cases, and a Claude plugin generated from them.

- **Changing a rubric, judge, agent, or edge case:** `archetypes/handoff_NN_*.md` is the source of truth. Read [CODING_STANDARDS.md](CODING_STANDARDS.md) for what must change together.
- **Before a commit:** run the checks in [.github/workflows/checks.yml](.github/workflows/checks.yml). They are offline and take seconds.
- **What is verified, tested, or open:** [STATUS.md](STATUS.md). Records of live runs are in `self-evaluations/`.
- **Scoring edge cases with a live judge:** `python run_edge_cases.py --help`. Quote figures from its summary line.
- **Releasing:** [docs/RELEASING.md](docs/RELEASING.md).
- **Reviewing a change:** [CODING_STANDARDS.md](CODING_STANDARDS.md).
