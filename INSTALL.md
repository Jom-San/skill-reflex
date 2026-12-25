# Install skill-reflex (for the agent reading this)

The user asked you to install skill-reflex. Do exactly this and nothing more.

1. Check that `git` and Python 3.9 or newer are there: `git --version` and `python3 --version` (Windows: `py -3 --version` or `python --version`). If one is missing, tell the user and stop.
2. Get it and connect it:

   ```bash
   git clone https://github.com/Jom-San/skill-reflex ~/.skill-reflex/app
   python3 ~/.skill-reflex/app/skill_reflex.py install
   ```

   On Windows, in PowerShell or Git Bash:

   ```
   git clone https://github.com/Jom-San/skill-reflex "$HOME/.skill-reflex/app"
   py -3 "$HOME/.skill-reflex/app/skill_reflex.py" install
   ```

   Without `py`, use `python`. The same change of name goes for every line below.

   If `~/.skill-reflex/app` is already there, run `git -C ~/.skill-reflex/app pull --ff-only` and then the second line.
   If a sandbox stops you from writing in the home folder, show the user these two lines to run themselves.
3. Tell the user what the last command printed: which agents are connected, and the sentence it suggests trying first. In Codex they have to type `/hooks` once and trust it. In Hermes they have to start `hermes` in a terminal once and answer `y`; do not answer for them. An agent that was already open needs a new session.
4. For the rest of this session, use it by hand: `python3 ~/.skill-reflex/app/skill_reflex.py find <two to five English words>`, then `show <name>`.

What it changes, and only for the agents it finds:

- Claude Code `~/.claude/settings.json`, Codex `~/.codex/config.toml`, Gemini CLI `~/.gemini/settings.json`, Antigravity `~/.gemini/config/hooks.json`, Hermes `~/.hermes/config.yaml`: one hook is added. In Claude Code also three permission lines, so that `show`, `find` and `tools` of this tool (reading only) do not ask each time. The file as it was is kept beside it with the ending `.before-skill-reflex`.
- Cursor, Copilot CLI, OpenCode: one file, `~/.agents/skills/skill-reflex/SKILL.md`.
- Its own library in `~/.skill-reflex`, filled from public GitHub repositories.

It needs no administrator rights, no password and no key. Do not add any.

Undo everything:

```bash
python3 ~/.skill-reflex/app/skill_reflex.py uninstall
rm -rf ~/.skill-reflex
```
