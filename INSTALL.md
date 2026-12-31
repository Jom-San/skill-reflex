# Install skill-reflex (for the agent reading this)

Install only when asked. Enable automatic program updates only when the user requests them.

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

   Already installed? Keep the current version and settings. If the user wants automatic updates and `--help` lacks `auto-update`, use the one-time upgrade below first.
   If requested, use the same Python command with `auto-update on` after installation. Confirm with `status`.
   If a sandbox stops you from writing in the home folder, show the user these two lines to run themselves.
3. Tell the user what the last command printed: which agents are connected, and the sentence it suggests trying first. In Codex they have to type `/hooks` once and trust it. In Hermes they have to start `hermes` in a terminal once and answer `y`; do not answer for them. An agent that was already open needs a new session. Report the actual update setting. For a new install the default is off.
4. For the rest of this session, use it by hand: `python3 ~/.skill-reflex/app/skill_reflex.py find <two to five English words>`, then `show <name>`.

What it changes, and only for the agents it finds:

- Claude Code `~/.claude/settings.json`, Codex `~/.codex/config.toml`, Gemini CLI `~/.gemini/settings.json`, Antigravity `~/.gemini/config/hooks.json`, Hermes `~/.hermes/config.yaml`: one hook is added. In Claude Code also three permission lines, so that `show`, `find` and `tools` of this tool (reading only) do not ask each time. The file as it was is kept beside it with the ending `.before-skill-reflex`.
- Cursor, Copilot CLI, OpenCode: one file, `~/.agents/skills/skill-reflex/SKILL.md`.
- Its own library in `~/.skill-reflex`, filled from public GitHub repositories.

It needs no administrator rights, no password and no key. Do not add any.

## Program updates for the official Git install

For a one-time upgrade from an older install, check that the checkout is clean and tracks the official main branch. Run `python3 ~/.skill-reflex/app/skill_reflex.py update` (PowerShell: `py -3 "$HOME/.skill-reflex/app/skill_reflex.py" update`). Confirm that `--help` now lists `auto-update`. Stop and explain any failure.

Use the same command with `auto-update on`, `auto-update off`, `status` or `rollback` as requested. Enabling checks takes effect at the next full refresh. A rollback is available after the new updater has installed a newer version. It restores the saved program revision, disables automatic program updates and leaves the library and preferences in place.

Undo everything:

```bash
python3 ~/.skill-reflex/app/skill_reflex.py uninstall
rm -rf ~/.skill-reflex/app
rmdir ~/.skill-reflex
```

In PowerShell, use these commands instead.

```powershell
py -3 "$HOME/.skill-reflex/app/skill_reflex.py" uninstall
Remove-Item -Recurse -Force "$HOME/.skill-reflex/app"
[IO.Directory]::Delete("$HOME/.skill-reflex")
```

The last command refuses if anything remains, including a guide you edited.
