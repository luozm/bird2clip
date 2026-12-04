# Working on this skill

[SKILL.md](SKILL.md) is what a photographer's agent reads. This file is for changing the skill.

- Boundaries: [dev/PRODUCT.md](dev/PRODUCT.md). Why things are as they are: [dev/DECISIONS.md](dev/DECISIONS.md).
  Numbers behind them: [references/lessons.md](references/lessons.md). Plans: [dev/ROADMAP.md](dev/ROADMAP.md).
- Prove a change on real material ([dev/TEST-MATERIAL.md](dev/TEST-MATERIAL.md)), then log the run in [dev/TRIALS.md](dev/TRIALS.md).
- Before committing:
  - the self-test passes (`uv run scripts/selftest.py`, 5 s);
  - no names, places, dates, file names or paths from anyone's photos;
  - SKILL.md stays under about 100 lines.
- Write only to the scratchpad and the output folder, never beside a source file.
