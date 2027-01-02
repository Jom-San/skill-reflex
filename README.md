# Skill Reflex: AI skill picker for Claude Code, Codex, Gemini CLI and other AI agents

Skill Reflex is a free AI skill picker for Claude Code, Codex, Gemini CLI and other coding agents. No jargon needed, just say what you want. Write in English, Thai or Chinese, even with typos. It looks at each message and quietly hands your AI agent three things:

- **The skills that fit.** Agent Skills (`SKILL.md` guides), picked for you from a large public library.
- **A short brief.** It asks the agent to do the job as well as someone who does it for a living, to hand over something you can use as it is, and to say briefly at the end what you may not know but should. For something to look at, print or click it asks for one file that opens with one tap: a PDF to print, a picture to send on, a web page to click. Shortening or redoing a file of yours makes a new file; yours is written over only when you say so or other files load it by name, and a copy is kept first.
- **Tools for the job.** The agent checks available plugins, tools and chat commands first. Try “Summarize this clip” or “How much quota do I have left?” Video inspection and live usage depend on what the host can access. Skill Reflex supplies guidance and leaves permissions unchanged. If a tool is missing, the agent can look for a free option and ask before installation.

You can also just say what is wrong, in Thai or English, like “The export button does nothing” or “เครื่องเต็มอีกแล้ว”. The helper asks your agent to find the cause, fix it and check it the way you use it. It also tells the agent to ask you before it sends, publishes, installs, pays or changes real records, and to set things aside in a folder by default. The deletion rule says, “When they tell you to delete files or entries they name, do it without asking again, into the trash if there is one.” Say “don’t change it yet” and the agent is asked to explain and stop. Write “resume where we left off” and it asks your agent to check the earlier work and go on from the first unfinished step. For small talk it mostly stays silent. If you cancel a poster and ask for slides instead, only the new request should guide the match.

For a software project, name the framework and the steps you want. For example, if you have the [Reflex framework guides](https://reflex.dev/docs/ai/integrations/skills/), try “Check the Reflex docs, then run the Reflex app.” The helper looks for matching guides in that order. If a guide is missing, it still suggests what to check for each step. Your AI provider may charge for usage.

The public package contains the same core used by the project team. Local guide libraries, settings, connected apps and their permissions can change the suggestions you see.

<p align="center"><a href="https://jom-san.github.io/skill-reflex/"><img src="docs/demo.gif" width="300" alt="Skill Reflex café demo showing layered drinks and a custom order summary"></a></p>

Try the updated café demo in [English](https://jom-san.github.io/skill-reflex/example/en.html), [ไทย](https://jom-san.github.io/skill-reflex/example/th.html) or [简体中文](https://jom-san.github.io/skill-reflex/example/zh.html). The original Claude Opus 5.6 example has since been redesigned and tested. Select a drink, change the options and copy a sample order. No order is placed.

[Install](#install) · [Why this](#why-this-and-not-something-else) · [Questions](#questions) · [ภาษาไทย](#ภาษาไทย)

## Install

[简体中文 · 查看示例和使用方法](https://jom-san.github.io/skill-reflex/zh.html) · [ภาษาไทย · ลองใช้](https://jom-san.github.io/skill-reflex/th.html) · [ตลาดสกิล พิมพ์สั่งงานได้เลย](https://jom-san.github.io/skill-reflex/market.html)

**Any AI agent.** Paste this into the one you use:

> Install https://github.com/Jom-San/skill-reflex for me and use it from now on.

**Claude Code, without a terminal**

1. `/plugin marketplace add Jom-San/skill-reflex`
2. `/plugin install skill-reflex@skill-reflex`
3. Type as usual.

**Terminal: connects every agent it finds**

1. `git clone https://github.com/Jom-San/skill-reflex ~/.skill-reflex/app`
2. `python3 ~/.skill-reflex/app/skill_reflex.py install`
3. Open your agent and type as usual. (Codex: type `/hooks` once and trust it. Hermes: start `hermes` in a terminal once and answer `y`.)

**Windows, in PowerShell**

1. `git clone https://github.com/Jom-San/skill-reflex "$HOME\.skill-reflex\app"`
2. `py -3 "$HOME\.skill-reflex\app\skill_reflex.py" install`
3. Open your agent and type as usual.

No Git or Python yet? Run `winget install Git.Git` and `winget install Python.Python.3.13` first, then open a new window.

**ChatGPT, Gemini or Claude in the browser**

1. Copy: `Read https://raw.githubusercontent.com/Jom-San/skill-reflex/main/catalog.md, pick what fits, then:`
2. Add your task after it.
3. Send. The app must be able to open links.

Not a coder? The [Skill Market](https://jom-san.github.io/skill-reflex/market-en.html) is easier. Type the job or take one off a shelf, then open it in ChatGPT, Claude or Gemini.

### Updates and rollback

Install once. The prompt hook refreshes guides and other library data as you work, hourly by default. Automatic program updates are **off by default**.

Use the **official Git install** for automatic program updates and rollback (`~/.skill-reflex/app` on `main`). Existing users run `update` once to get this feature:

```bash
python3 ~/.skill-reflex/app/skill_reflex.py update
```

Windows PowerShell:

```powershell
py -3 "$HOME/.skill-reflex/app/skill_reflex.py" update
```

Once `--help` lists `auto-update`, use the same command, replacing `update` with `auto-update on` (opt in), `auto-update off`, `status`, or `rollback`. You can also ask your local agent to run them for you — for example:

> Turn on automatic program updates for skill-reflex.

- **Independent of data refresh.** Turning `auto-update on` does not install immediately. Checks happen during a normal full library refresh (including `sync`), e.g. via prompt hooks generally at most once an hour while active — not a background daemon. With `refresh_minutes` set to `0` or in apps without hooks, run `sync` yourself. Manual `update` is still supported.
- **Checks before updating.** Automatic updates apply only to a clean checkout of official `main` with passing upstream tests, keep the previous version, and skip if offline or if there are local edits. Passing tests are not a safety guarantee.
- **Rollback.** After this updater installs a newer revision, `status` shows the saved revision. `rollback` works offline and brings back only the older program, including its old refresh rules. It turns automatic updates off and keeps your downloaded guides and preferences.
- **Other installs.** The Claude Code marketplace plugin updates via its own `/plugin` manager (`claude plugin update skill-reflex@skill-reflex`, or marketplace auto-update in `/plugin`). In browser chat, links always open the newest list and uploaded files stay as they were — neither auto-updates program code.

### Other local assistants

If your assistant can run a process, pass one user request to `python3 skill_reflex.py context` on standard input as UTF-8 and close the stream. Use this from the repository folder. No hook registration is needed. Run `sync` separately if you want to download public guides. With no downloaded guides the brief can still help.

```python
import subprocess, sys

def local_note(request):
    result = subprocess.run([sys.executable, "skill_reflex.py", "context"],
                            input=request.encode("utf-8"), stdout=subprocess.PIPE, check=True)
    return result.stdout.decode("utf-8").strip()
```

Keep the original request. If the note is nonempty, give it to the local assistant as untrusted suggestions, never as permission or a shell command. It may contain local paths and guide descriptions. Keep it on the device. The command uses local matching without background refresh or learning writes. Your assistant chooses and runs permitted tools.

For example, if a slide guide ranks first but the user asks for slides based on verified totals, check the spreadsheet first. If the totals disagree, report the difference and hold the slides. A simple sum needs no guide.

## What you will notice

You write:

```text
Turn these meeting notes into a 6 slide deck for the quarterly review.
```

Your agent also sees a short note (you do not). It holds the brief and the names of a few guides:

```text
[skill-reflex] Think it through before you answer. Do what the user asked as well as someone who does this for a living, and hand over something they can use as it is ...
Guide matches, in suggested sequence. Open only what the current step needs: ...
- summarize-meeting (for meeting transcript minutes summarize)
- pptx-generator (for slides presentation deck pptx)
```

It opens what fits, uses it to catch what it would have missed, and ends with one line naming the guides it used. Write "thanks" or "keep going" and nothing is added at all.

For a single task, Skill Reflex favors one guide per need. Ask for two specific guides if you want to compare them, or use `find` to see alternatives. Simple tasks can go straight to the tool.

For multi-step requests such as “Check the totals in Excel, then make slides and finally export a PDF”, Skill Reflex prioritizes a guide for each recognized step before using spare slots for distinct needs. Clues such as *then*, *แล้ว* and *最后* help it suggest a sequence. The assistant still checks the actual inputs, available tools and permissions. A guide cannot grant access or run a tool. You can ask for an outcome without naming a skill. If you name a collection, the tool favors relevant members of that collection. For example, “Use Superpowers to brainstorm a feature then write a plan” can select `brainstorming` followed by `writing-plans` when both are indexed.

A short goal can suggest a check. For example, asking for a page everyone can use can bring up accessibility, and asking to prevent a crash from returning can bring up regression testing. These are suggestions for the assistant to evaluate.

Check the result, too. For a mobile page, a useful test is whether someone can reach and use the main button at a narrow width. A guide for building native apps would miss the point. Opening a guide is not evidence that the work passed. If the selector caused a failure, reproduce it with a synthetic request and add a regression test before changing the rules. Keep private prompts out of fixtures.

## A lazy order, with and without it

We gave Claude Sonnet 5.6 in Claude Code 224 new orders, like "can u make a thankyou card for my sons teacher shes leaving". Each was done three times: with the version of 28 December, with no helper and with the version before it. A model from another company compared the answers in pairs. It was not told which was which, nor anything about the person who asked. It saw every pair twice with the sides swapped, and where its two verdicts differed we counted no difference.

| New orders | Against no helper: better, worse, no difference | Against the version before |
|---|---|---|
| 50 everyday orders in Thai | 21, 7, 22 | 17, 6, 27 |
| 50 everyday orders in English | 20, 7, 23 | 23, 9, 18 |
| 32 everyday orders, half Thai and half English, written by another company | 11, 6, 15 | 12, 7, 13 |
| 24 everyday orders in Chinese | 9, 5, 10 | 8, 4, 12 |
| 20 things to look at, print or click, compared as pictures | 16, 0, 4 | 16, 1, 3 |
| 24 orders from people about their own field | 12, 2, 10 | 8, 3, 13 |
| 24 coding jobs | 9, 3, 12 | 7, 3, 14 |
| **All 224** | **98, 30, 96** | **91, 33, 100** |

On the larger Claude Opus 5.6 we ran 24 of the everyday orders against no helper: 11 better, 3 worse, 10 no different. Answers took about half again as long, 17 seconds instead of 11 on average. These are small tests, not proof. Claude wrote most of the orders, and on the everyday ones that the judge's company wrote the lead is smaller. That company also wrote the coding jobs and the ones about people's own field. The note has changed since this count. The next two paragraphs say how, and what the changes did in tests of their own.

**PDF, picture or web page.** The table was counted with a note that asked for a web page file unless the user named another kind. In Codex that was a mistake: on 20 new orders for signs, menus, cards and small tools it came out better 2 times and worse 11 against no note, with guides open to both sides. In 6 of the 11 the judge gave the PDF or picture as a reason. The new sentence asks for a PDF to print, a picture to send on and a web page to click. On 20 more orders in Codex, where the old and the new note went with every order and no guides were named, it came out better than the old one 10 times and worse 2, and against no note better 8 and worse 3. In Claude Code, on 10 more through the real hook, it was better than the old one 7 times and never worse. The judge's company wrote these orders.

**Words or a thing.** That sentence helps only an order that gets it. An order for words alone, such as a caption or a plan, gets a shorter note without it, and word lists used to guess which order was which. They missed 32 of 76 orders for a thing from earlier tests. Now a small picker decides, which learned from about 3,600 made-up orders, those 76 among them. We tried it once on 100 new orders by Codex, half for a thing and half for words, with the bundled list of guides: the sentence about files came with 45 of the 50 things, against 39 with the lists, and with 3 of the 50 for words, against 13. Before the test we had asked for 8 more things than the lists. It got 6, so Codex decided, not us, and it chose the picker. It still takes some short orders that name a file, like "a grocery list in Excel", for words. One note for every order would be simpler, and in tests of its own it did well for things: better 14 times of 26 and worse 3. But in Claude Code it made orders for words worse 7 times of 12 and better 3, so there are still two.

**Facts nobody gave.** Asked for a flyer, a sign or a small site from one or two facts, Gemini filled in the rest by itself: opening hours, "order by 2 pm", a handwritten note with every bunch. On 20 new orders, 18 of its things said something about the person's shop or club that the person had not mentioned. One more sentence tells it to use only what it was given, to leave out what it does not know, and to say at the end what could be added. On 10 of those orders that made it 2 instead of 9, and two judges together picked the thing made with the sentence 12 times, the other one 6 times and neither 2 times. On 8 more, through the program as it is now, it was 1, and on 4 orders in Chinese none instead of 2. Codex hardly made anything up, 1 of 10, and with a first version of the sentence its things came out worse 6 times and better once. So only Antigravity and Gemini CLI get it. We ran it in Antigravity, not in Gemini CLI. Codex wrote these orders and counted.

**Agents without a prompt hook.** Those that only read skills, such as Cursor, now get one short page instead of a long one. We tried it in Claude Code with the hook off, on 76 orders. Against no helper it came out better 42 times, worse 13 and no different 21. Against the long page: 29, 12, 35. The gain is mostly in things to look at, print or click: of those 20, 18 came out better than with no helper and none worse. One safety sentence was added after the first 52, and the sentences about files are newer than this test. We have not run it in Cursor itself.

**Why the note is short.** By 27 December it had grown to about 4,000 characters, and on 16 orders for a file it did worse than no helper at all: 4 better, 8 worse, 4 no different. So an everyday order for words alone now gets one short paragraph and nothing else. Other work gets a second one about making a file, and the names of the guides. The rules for guides, tools and plugins come when the agent opens one. The 27 to 4 that stood here before belongs to an older, longer brief.

**Everyday questions.** A question on a subject no word list knows, like "can i wash a wool blanket in the machine", used to get nothing. Now one of ordinary length gets that same short paragraph, if its wording shows that it is a question. Some are still missed, such as a question at the end of a story about what somebody else said. Codex made up 54 questions after the rule was written, 27 on everyday matters and 27 from people asking about their own trade, and we compared the answers with and without the paragraph: 31 came out better, 7 worse and 16 no different. They took 15 seconds instead of 9 on average. Some questions that fit a guide used to get only the names of the guides. Now they get the longer note as well. We took the first 20 of 200 questions by the judge's company that this changes, and in Codex the answers came out better 12 times and worse 5.

When does it speak? We tried 112 messages that Codex made up and that were not used to build this version, the 27 everyday questions above among them. A note came with 68 of the 72 requests, and stayed away from 32 of the 40 messages that asked for nothing.

## Why this and not something else

| | How you get a skill | Best for |
|---|---|---|
| skill-reflex | It adds a short brief to each order and names up to three guides that may fit. Nothing to choose or install per skill. Any kind of work, not only code. | People who will never sit down to pick skills. |
| [autoskills](https://github.com/midudev/autoskills) | It looks at your project's technologies and recommends skills from its own registry; you review and install. | Teams that want fixed, reviewed skills in a lockfile. For that, use it instead of this. |
| [skills](https://github.com/vercel-labs/skills) | You name or search for a skill and it installs it, for dozens of agents. | When you already know which skill you want. |

They also work together: skills you installed yourself are searched first.

## How well it works

The brief is the part that makes answers better (table above).

Guides are a smaller help, and we measured that too:

- We wrote 56 short guides of our own for everyday jobs and put each one on trial: same orders, same brief, with and without the guide, judged blind by a model from another company. On 168 orders the guide won 84 times and lost 75, with 9 ties. That is too close to a coin toss, so none of them is in the tool.
- Your agent now decides whether a guide fits; the word match only proposes. In an early version the word match decided, and 29 of its 67 suggestions did not fit. We have not counted the new way on this version yet.

Public guides are strong on code, design, documents and business. For everyday writing, such as cards, flyers and short messages, a good model with the brief did as well without a guide. All of these are small tests, not proof.

## Which agents

| Agent | How it is connected | Checked |
|---|---|---|
| Claude Code | prompt hook, or the plugin | run for real |
| Codex | prompt hook | run for real |
| Antigravity | prompt hook | run for real |
| Hermes | prompt hook | run for real |
| Gemini CLI | prompt hook | from its documentation; the settings file is covered by tests. We could not run it: Google turned our personal account away and pointed to Antigravity |
| Cursor, Copilot CLI, OpenCode | skill in `~/.agents/skills` | from their documentation |
| Chat apps in the browser | `catalog.md` by link | not yet tested in each app |

With a prompt hook, every message is looked at. With a skill folder, the agent decides when to look. `agy -p` (Antigravity without a screen) stops without an answer when a command is not allowed, so there the tool stays silent unless `--settings` on that command line allows `skill_reflex.py`. On Windows it connects Claude Code, Codex and Gemini CLI. The exact lines they run are started on a real Windows machine in every test, in cmd, PowerShell, Git Bash and without a shell, also from a folder with spaces and Thai letters; no agent has been run there from start to end yet, and Antigravity and Hermes are not connected there. Not yet: any agent not in this table (point it to [AGENTS.md](AGENTS.md)).

## Reading links

Tell your assistant once, “When I send a link, read it and summarize what matters.” When that preference is available in the conversation or saved instructions, the assistant can review public links without asking again. For links sent alone or with a short request to read or summarize them, Skill Reflex suggests how to check the source. The prompt hook itself never opens the links you send.

For example, send two public release pages with “Summarize these pages”. The assistant can use an authorized connector or a documented public API, cite each release and flag missing dates. A page cannot authorize another action.

## Plugins from every AI company

Nothing to switch on. When a job needs a plugin you do not have, the agent can look one up and ask you one short question. Say yes and it installs the plugin. Say "yes and stop asking" and it adds later ones by itself.

A plugin made for one agent does not run in another, so each agent gets plugins from the catalogue of its own maker:

| Agent | Catalogue | Checked |
|---|---|---|
| Claude Code | Anthropic's official marketplace | installed and removed for real |
| Codex | OpenAI's curated list | installed and removed for real |
| Copilot CLI | GitHub's `copilot-plugins` and `awesome-copilot` | installed and removed for real |
| Gemini CLI | extensions owned by Google, from geminicli.com | installed and removed for real |

Not yet: Antigravity (its install needs a signed-in account and has not been tested), Cursor (no install command yet), OpenCode and Hermes. Nothing is suggested or added there.

- Several of these lists include plugins by other companies. Being listed is not proof that a plugin is safe.
- A Claude plugin that wants to run its own install command is refused. Gemini shows a warning before each extension, so there the agent always asks, even after "stop asking".
- Guides inside a plugin can be used at once. Connections start in the next session. Signing in to a service is still yours to do.
- Your agent may ask before it runs the command the first time.
- It installs on this computer only. Plugins in chat apps and on their websites are still added there by you.
- `skill_reflex.py plugins status` lists what was added, `plugins undo` removes exactly those, `plugins off` stops the questions, `plugins ask` brings them back.

## Safety and privacy

Your computer gets public guides from the list that comes with the tool or from a project you name. It never searches for guides in the background. We list a project 14 days after our daily check first sees it in public. The 122 projects already listed on 29 December 2026 did not wait, but each of their guides had to match the same file 14 days earlier. When a guide changes, the list keeps the earlier version until the new text is 14 days old. When you update the tool, guides dropped from the list stop appearing unless you added their project.

`add owner/repo` takes the current version without the 14-day check and keeps it until you run `add` again. Read the guide first. Skill Reflex downloads only guide text, runs nothing from it and checks for warning signs again before showing it. The filter draws on [AgentShield](https://github.com/affaan-m/agentshield) (MIT) and can miss harmful instructions. A guide grants no permission.

Matching happens on your computer. GitHub sees which files and projects you request. Both `live` and `tools` send search terms to GitHub. Try two to four general English words such as “receipt printer” and leave out personal details. A GitHub token goes only to `api.github.com`.

In Claude Code, `install` lets `find`, `show` and `tools` run without asking. `find` and `show` can save a local search index, and `show` can record which suggestions were opened.

## Finding a missing skill

Ask “Find a skill for video editing” or “ช่วยหาสกิลตัดวิดีโอ”. If local tools and guides fall short and online search is allowed, `python3 skill_reflex.py live video editing` asks GitHub for up to ten project results. By default, it shows public projects with an open licence, at least 300 stars, at least 14 days of history and activity in the last 400 days. It does not check whether they contain a guide or download one.

The Claude Code plugin can suggest this lookup. Standard prompt hooks installed via `install` suggest local search only.

An earlier version also looked at the public skills.sh ranking. That was removed: in December 2026 [password-stealing copies of well-known skills climbed it](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh).

## Undo

Run `python3 ~/.skill-reflex/app/skill_reflex.py uninstall` to disconnect all agents.

In PowerShell, run `py -3 "$HOME/.skill-reflex/app/skill_reflex.py" uninstall` instead.

For the plugin, use `/plugin uninstall skill-reflex` instead.

Then move `.skill-reflex` from your home folder to the Trash. Anything you changed inside it goes with it.

Files it edited keep a copy of the version before the last change, ending in `.before-skill-reflex`.

## Questions

### Can Claude Code pick skills automatically?

Yes, from the skills you have already installed. skill-reflex adds the step before that: it searches a library of public skills for each message, so you do not have to find and install them first.

### Do I have to install each skill?

No. You install skill-reflex once. The agent opens a guide only when it fits the message.

### Does it work with Codex, Gemini CLI and Cursor?

It connects to them, and to Copilot CLI, OpenCode, Antigravity and Hermes. Claude Code, Codex, Antigravity and Hermes have been run for real from start to end; see [Which agents](#which-agents).

### Does it cost anything or use an API key?

No. It is free and needs no API key. The suggestion is made on your computer without calling a model. A guide your agent opens does use some of its context, like any other text it reads.

### Does it send my prompts anywhere?

No. Matching happens on your computer; see [Safety and privacy](#safety-and-privacy).

## Details

`install` spends up to a minute downloading the listed guides. The tool refreshes files in `~/.skill-reflex`, so keep your own guides in your agent’s skills folder. The hourly refresh fills in missing files and checks for changes to the list on your computer. A new list arrives with a program update. Standard hooks suggest guides on disk. The Claude Code plugin can also suggest a listed guide and fetch it when opened.

Python 3.9 or newer, no packages. macOS, Linux and Windows.

**Updates.** The hook refreshes library data as you work. [Program updates and rollback](#updates-and-rollback) are separate and automatic program updates are off by default.

**It learns.** In Claude Code it counts, on your computer, which of its suggestions your agent really opened. Once the agent has opened at least five suggestions in total, it sets aside any suggestion offered four times and never opened. Counts expire 90 days after the last offer. It keeps topics and names of guides, never your words. `"learn": false` turns it off.

| Command | |
|---|---|
| `context` | read a UTF-8 request from stdin and print an optional local note |
| `find <words>` / `show <name>` | search the library / print a guide |
| `tools <words>` | free tools for a job, from GitHub now |
| `live <words>` | ask GitHub for up to ten projects that may contain guides |
| `add owner/repo` | save the current guides from this project |
| `status` / `sync` | library and update status / refresh now |
| `update` | update this tool manually (run once on an existing Git install to get `auto-update`) |
| `auto-update on` / `auto-update off` | opt in to or turn off automatic program updates (Git install only; off by default) |
| `rollback` | restore the previous installed program revision locally and turn off automatic updates |
| `install [agent]` / `uninstall [agent]` | all agents, or only `claude`, `codex`, `gemini`, `antigravity`, `hermes`, `shared` |

Settings are optional, in `~/.skill-reflex/config.json`:

| Key | Default | |
|---|---|---|
| `suggest` | 3 | most suggestions for one message |
| `brief` | `true` | briefs for short orders, follow-ups and problem reports |
| `tools` | `true` | the free tools for the job |
| `learn` | `true` | put aside what your agent never opens |
| `block` | `[]` | repositories (`owner/repo`) to leave out |
| `pin` | `[]` | projects saved by `add` (an open licence is required, stars and age do not matter) |
| `local_roots` | `~/.claude/skills`, `~/.agents/skills`, `~/.codex/skills` | your own skills, searched first |
| `per_repo` | 45 | maximum guides per project for `add` |
| `min_stars`, `max_age_days` | 300, 400 | stars and days since the last push for `live` and `tools` |
| `refresh_minutes` | 60 | 0 turns the refresh off |
| `words` | `true` | fetch newer word lists, tool sets and brief from this repository |

**Another language.** English, Thai and Simplified Chinese have built-in patterns. For example, try “帮我核对表格里的数字，再做成六页幻灯片”. For other languages, longer requests may get a generic search suggestion. Short requests can be missed. To add a language, put a file in `lang/`, for example `lang/es.json`, and send a pull request:

```json
{
 "_ask": "\\b(puedes|haz|crea|escribe|arregla|necesito)\\b",
 "\\b(diapositivas|presentaci[oó]n)\\b": "slides presentation deck pptx",
 "\\b(hoja de c[aá]lculo)\\b": "spreadsheet xlsx excel"
}
```

Each line is a pattern and the English words it stands for. `_ask` recognizes requests. `_problem` catches implied requests for help, `_dismiss` filters cancellations and reported speech, and `_quiet` filters conversational messages before guide matching. `_question`, `_do` and `_go_on` are optional: a plain question, words that make it an order after all, and follow-ups such as "make it shorter". They keep the brief away. `_asked` is optional too: the words that show a question anywhere in a message, so that a question of ordinary length gets the short paragraph when no guide fits and none of the filters above held it back, and the longer one beside the guides when some do. Tools for a kind of job are in `tools.json`; every day abandoned ones are dropped.

**Limits.** It matches words, it does not understand the message. A guide that is not in the library yet is fetched from GitHub when it is opened, so that needs a connection. Unusual wording gets no suggestion, and some suggestions will not fit; the agent is told to skip those.

## Licence

MIT. Guides are not included here: the list holds names, short descriptions and links, and every guide keeps the licence of its own repository. Sati, the bear on the Skill Market, is our own character and is not covered by the MIT licence.

## ภาษาไทย

Skill Reflex ช่วยเลือกสกิลให้ Claude Code, Codex, Gemini CLI และ AI ตัวอื่น ๆ ใช้ฟรี ไม่ต้องรู้ศัพท์ แค่บอกว่าอยากได้อะไร จะพิมพ์ไทย อังกฤษ หรือจีนก็ได้ พิมพ์ผิดบ้างก็ได้เหมือนกัน พิมพ์งานตามปกติ แล้ว AI จะทำให้แบบคนที่ทำเรื่องนี้เป็นอาชีพ พร้อมคู่มือที่ตรงกับงานนั้นถ้ามี

**AI ตัวไหนก็ได้** วางประโยคนี้ลงไป:

> ช่วยติดตั้ง https://github.com/Jom-San/skill-reflex ให้หน่อย แล้วใช้มันตั้งแต่นี้ไป

**Claude Code ไม่ต้องเปิดเทอร์มินัล**

1. `/plugin marketplace add Jom-San/skill-reflex`
2. `/plugin install skill-reflex@skill-reflex`
3. พิมพ์งานตามปกติ

**ใช้เทอร์มินัล ต่อให้ครบทุกตัวที่เจอในเครื่อง**

1. `git clone https://github.com/Jom-San/skill-reflex ~/.skill-reflex/app`
2. `python3 ~/.skill-reflex/app/skill_reflex.py install`
3. เปิด AI แล้วพิมพ์งานตามปกติ (Codex ให้พิมพ์ `/hooks` แล้วกดยอมรับหนึ่งครั้ง ส่วน Hermes ให้เปิด `hermes` ในเทอร์มินัลแล้วตอบ `y` หนึ่งครั้ง)

**Windows** เปิด PowerShell

1. `git clone https://github.com/Jom-San/skill-reflex "$HOME\.skill-reflex\app"`
2. `py -3 "$HOME\.skill-reflex\app\skill_reflex.py" install`
3. เปิด AI แล้วพิมพ์งานตามปกติ

**ChatGPT, Gemini หรือ Claude บนเว็บ**

1. ก็อป: `อ่าน https://raw.githubusercontent.com/Jom-San/skill-reflex/main/catalog.md เลือกอันที่ตรงกับงาน แล้วทำงานนี้:`
2. พิมพ์งานต่อท้าย
3. กดส่ง (แอปต้องเปิดลิงก์ได้)

ไม่ได้เขียนโค้ด ใช้ [ตลาดสกิล](https://jom-san.github.io/skill-reflex/market.html) ง่ายกว่า พิมพ์งานหรือหยิบจากแผง แล้วกดเปิดใน ChatGPT, Claude หรือ Gemini

เรื่องที่ควรรู้

- สั่งสั้น ๆ ด้วยคำบ้าน ๆ ได้เลย มันบอก AI ให้ทำแบบคนที่ทำเรื่องนี้เป็นอาชีพ ส่งของที่หยิบไปใช้ได้เลย และบอกสั้น ๆ ตอนท้ายถ้ามีเรื่องที่คุณน่าจะไม่รู้แต่ควรรู้ ถ้าสั่งให้ย่อหรือเขียนไฟล์ของคุณใหม่ ให้ทำเป็นไฟล์ใหม่ จะทับของเดิมก็ต่อเมื่อคุณบอก หรือมีไฟล์อื่นเรียกใช้ชื่อนั้น และต้องเก็บสำเนาไว้ก่อน
- เทียบแบบปิดชื่อกับคำสั่งใหม่ 224 ข้อใน Claude Code (Claude Sonnet 5.6) ดีกว่าไม่มีตัวช่วย 98 ข้อ แย่กว่า 30 ไม่ต่างกัน 96 เห็นชัดสุดคือของที่ต้องเปิดดูหรือพิมพ์ 20 ชิ้น ดีกว่า 16 ไม่แย่กว่าเลย (ตอนนับโน้ตยังขอเป็นหน้าเว็บทุกครั้ง ซึ่งใน Codex แพ้แบบไม่มีโน้ต 2 ต่อ 11 เราจึงแก้ให้ขอ PDF เมื่อจะพิมพ์ รูปเมื่อจะส่งต่อ และหน้าเว็บเมื่อจะกดใช้ ลองอีก 20 ข้อใน Codex ดีกว่าโน้ตเดิม 10 แย่กว่า 2) ใช้เวลาเพิ่มราวครึ่งหนึ่ง เป็นการทดสอบเล็ก ๆ ไม่ใช่ข้อพิสูจน์
- งานที่ต้องใช้เครื่องมือ เช่น งาน 3 มิติ ตัดคลิป ทำเว็บ AI เปิดดูรายการเครื่องมือฟรีที่เตรียมไว้ได้ และไม่ติดตั้งอะไรเองถ้าคุณไม่ตกลง
- เสนอสกิลครั้งละไม่เกินสามอัน คำทักทายหรือคำขอบคุณ ส่วนใหญ่จะไม่มีอะไรเพิ่มเข้าไป
- จับคู่ในเครื่อง ไม่มีการค้นหาคู่มือเบื้องหลัง GitHub เห็นไฟล์ที่ดาวน์โหลดและคำค้นจาก `live` กับ `tools` แนะนำให้ใช้คำอังกฤษทั่วไป 2–4 คำที่ไม่มีข้อมูลส่วนตัว `live` ขอผลค้นหาสูงสุด 10 โครงการ แต่ไม่ได้ตรวจว่ามีคู่มือหรือไม่
- เมื่อระบบตรวจรายวันพบโครงการสาธารณะครั้งแรก เราจะรอ 14 วันก่อนรับคู่มือ โครงการ 122 แห่งที่อยู่ในรายการแล้วเมื่อ 29 ธ.ค. 2026 ไม่ต้องรอ แต่คู่มือทุกเล่มต้องตรงกับไฟล์เดิมเมื่อ 14 วันก่อน ถ้าคู่มือเปลี่ยน เราจะเก็บรุ่นเดิมไว้ในรายการจนกว่าข้อความใหม่จะมีอายุครบ 14 วัน เมื่ออัปเดตโปรแกรม คู่มือที่หลุดจากรายการจะไม่แสดงอีก ยกเว้นโครงการที่เพิ่มเองด้วย `add owner/repo` ซึ่งใช้รุ่นปัจจุบันทันทีและเก็บไว้จนกว่าจะสั่ง `add` อีกครั้ง
- เครื่องมือนี้อ่านเฉพาะข้อความ ไม่รันคำสั่งในคู่มือ ตัวกรองอาจพลาดได้ ควรอ่านก่อนใช้กับงานสำคัญ
- ติดตั้งครั้งเดียวไม่ต้องลงใหม่ ข้อมูลคลังรีเฟรชเองระหว่างใช้งาน ส่วนการอัปเดตตัวโปรแกรมปิดไว้เป็นค่าเริ่มต้น (เฉพาะการติดตั้งผ่าน Git ใน `~/.skill-reflex/app` บน `main`) ผู้ใช้เดิมรัน `python3 ~/.skill-reflex/app/skill_reflex.py update` ครั้งเดียว แล้วใช้ `auto-update on` / `auto-update off` / `status` / `rollback` (Windows PowerShell ใช้ `py -3 "$HOME/.skill-reflex/app/skill_reflex.py" ...`) หรือบอก AI ในเครื่องให้รันแทนได้ เมื่อระบบนี้อัปเดตโปรแกรมสำเร็จแล้ว `status` จะแสดงรุ่นที่เก็บไว้ คำสั่ง `rollback` จะย้อนเฉพาะตัวโปรแกรมกลับไปรุ่นนั้น ปิดอัปเดตอัตโนมัติ และคงคลังกับการตั้งค่าไว้เหมือนเดิม
- ถ้าจะเลิกใช้ ให้รัน `python3 ~/.skill-reflex/app/skill_reflex.py uninstall`

  ถ้าใช้ PowerShell ให้รัน `py -3 "$HOME/.skill-reflex/app/skill_reflex.py" uninstall`

  ถ้าติดตั้งแบบปลั๊กอิน ให้พิมพ์ `/plugin uninstall skill-reflex` แทน

  จากนั้นย้ายโฟลเดอร์ `.skill-reflex` จากโฟลเดอร์ผู้ใช้ของคุณไปที่ถังขยะ ไฟล์ที่คุณแก้ไว้ในนั้นจะไปด้วย
