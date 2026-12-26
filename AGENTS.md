# For agents

- The user wants skill-reflex installed: follow [INSTALL.md](INSTALL.md).
- You have no prompt hook and it is already installed: follow [skills/skill-reflex/SKILL.md](skills/skill-reflex/SKILL.md).
- You are changing this repository: one file, `skill_reflex.py`, standard library only, Python 3.9 or newer. Run `python3 -m unittest discover -s tests`. The words that lead to a topic are in `lang/`. `catalog.md` and `starter.json` are written by `skill_reflex.py catalog`; do not edit them by hand.
- When a skill update changes what users can do, update the English, Thai and Simplified Chinese text in `docs/index.html` in the same release. Verify both examples and the printable reports in USD, THB and CNY respectively.
