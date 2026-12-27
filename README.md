# skill-reflex: automatic skill picker for Claude Code, Codex, Gemini CLI and other AI agents

We built skill-reflex as a free, open-source project for everyone to use and share. You type a few words, as badly as you like. It looks at each message and quietly hands your AI agent three things:

- **The skills that fit.** Agent Skills (`SKILL.md` guides), picked for you from a large public library.
- **A brief based on the conversation.** The agent checks earlier work, resumes at the next step and asks one short question with options if the goal is still unclear.
- **Tools for the job.** The agent checks available plugins, tools and chat commands first. Try “Summarize this clip” or “How much quota do I have left?” Video inspection and live usage depend on what the host can access. Skill Reflex supplies guidance and leaves permissions unchanged. If a tool is missing, the agent can look for a free option and ask before installation.

You can also describe a problem in Thai or English, like “The export button does nothing” or “เครื่องเต็มอีกแล้ว”. The helper nudges your agent to use the context, suggest a first step and ask one short question if needed. Reporting a problem alone gives no permission to change files or send anything. For small talk and plain questions it mostly stays silent. If you cancel a poster and ask for slides instead, only the new request should guide the match. The assistant is prompted to look for counterexamples and try fresh cases after a correction.

For a software project, name the framework and the steps you want. For example, if you have the [Reflex framework guides](https://reflex.dev/docs/ai/integrations/skills/), try “Check the Reflex docs, then run the Reflex app.” The helper looks for matching guides in that order. If a guide is missing, it still suggests what to check for each step. Your AI provider may charge for usage.

The public package contains the same core used by the project team. Local guide libraries, settings, connected apps and their permissions can change the suggestions you see.

<p align="center"><a href="https://jom-san.github.io/skill-reflex/"><img src="docs/demo.gif" width="300" alt="Skill Reflex café demo showing layered drinks and a custom order summary"></a></p>

Try the updated café demo in [English](https://jom-san.github.io/skill-reflex/example/en.html), [ไทย](https://jom-san.github.io/skill-reflex/example/th.html) or [简体中文](https://jom-san.github.io/skill-reflex/example/zh.html). The original Claude Opus 5.6 example has since been redesigned and tested. Select a drink, change the options and copy a sample order. No order is placed.

[Install](#install) · [Why this](#why-this-and-not-something-else) · [Questions](#questions) · [ภาษาไทย](#ภาษาไทย)

## Install

[简体中文 · 查看示例和使用方法](https://jom-san.github.io/skill-reflex/?lang=zh) · [ภาษาไทย · ลองใช้](https://jom-san.github.io/skill-reflex/?lang=th) · [ตลาดสกิล หยิบงานไปวางในแชตได้เลย](https://jom-san.github.io/skill-reflex/market.html)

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
- **Rollback.** After this updater installs a newer revision, `status` shows the saved revision. Run `rollback` offline to restore it. It turns automatic updates off and keeps your library and preferences.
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

Your agent also sees a short note (you do not). It holds the brief, which tells it to find the right terms, picture the finished result, check facts and finish the job, and the names of a few guides:

```text
[skill-reflex] How to take this order. Infer the intended result and terminology ...
Guide matches, ranked by relevance. Choose only what the current step needs ...
- summarize-meeting (for meeting transcript minutes summarize)
- pptx (for slides presentation deck pptx)
```

It opens what fits, uses it to catch what it would have missed, and ends with one line naming the guides it used. Write "thanks" or "keep going" and nothing is added at all.

For a single task, Skill Reflex favors one guide per need. Ask for two specific guides if you want to compare them, or use `find` to see alternatives. Simple tasks can go straight to the tool. When you authorize delegation, the brief asks one lead to split independent work, reuse verified results and check quality on the same task.

For multi-step requests such as “Check the totals in Excel, then make slides and finally export a PDF”, Skill Reflex prioritizes a guide for each recognized step before using spare slots for distinct needs. Clues such as *then*, *แล้ว* and *最后* help it suggest a sequence. The assistant still checks the actual inputs, available tools and permissions. A guide cannot grant access or run a tool. You can ask for an outcome without naming a skill. If you name a collection, the tool favors relevant members of that collection. For example, “Use Superpowers to brainstorm a feature then write a plan” can select `brainstorming` followed by `writing-plans` when both are indexed.

A short goal can suggest a check. For example, asking for a page everyone can use can bring up accessibility, and asking to prevent a crash from returning can bring up regression testing. These are suggestions for the assistant to evaluate.

Check the result, too. For a mobile page, a useful test is whether someone can reach and use the main button at a narrow width. A guide for building native apps would miss the point. The brief asks the assistant to check compatibility, replace poor matches and test the result again. Opening a guide is not evidence that the work passed. If the selector caused a failure, reproduce it with a synthetic request and add a regression test before changing the rules. Keep private prompts out of fixtures.

## A lazy order, with and without it

We gave 32 short orders ("a poster for our garage sale saturday", "คิดโปรร้านซักผ้าให้หน่อย เงียบมาก"), none of them used while building the tool, to Claude Sonnet 5.6 twice, once with the brief and once without. Another company's model compared the answers without knowing which was which. It preferred the answer with the brief 23 times and the one without it 8 times, and saw no difference once. The answers with the brief took longer, 20 seconds instead of 14 on average, and were about a third longer. With the larger Claude Opus 5.6 the same 32 orders gave 27 to 4, with one tie, in 61 seconds instead of 40. These are small tests, not proof. The brief has one more rule since then, not counted in these numbers: do not hand the person steps the agent can do itself.

**Everyday orders typed in Thai now get one line, not the brief.** By 28 December the whole note had grown to about 4,000 characters. On 30 everyday Thai orders in Claude Code (Claude Sonnet 5.6) the answers with it won 9 times, lost 9 and tied 12 against no helper at all, so for these orders it earned nothing. We replaced it with one line that tells the agent who is asking: someone outside the field, on a phone, who will use the answer as it is and does not know what they do not know. On 50 new orders, written by another company's model and never used while building it, that line won 38, lost 3 and tied 9 against no helper. The same blind judge, when told nothing about the person, gave 25, 5 and 20. Told just as little, it preferred the new answers to those of the version before 23 times, the old ones 4 times, and saw no difference 23 times. An everyday order that also asks for a file or a picture gets the line and the guides. Code, video and other craft work still get the brief, and so do English and Chinese: the line has not been tried there.

When does it speak? Two other AI companies wrote 164 fresh messages. The brief came with 63 of the 80 jobs, and stayed away from 61 of the 84 messages that needed none (small talk, questions, follow-ups, corrections). A few small fixes came after that count.

## Why this and not something else

| | How you get a skill | Best for |
|---|---|---|
| skill-reflex | It adds a short brief to each order and names up to three guides that may fit. Nothing to choose or install per skill. Any kind of work, not only code. | People who will never sit down to pick skills. |
| [autoskills](https://github.com/midudev/autoskills) | It looks at your project's technologies and recommends skills from its own registry; you review and install. | Teams that want fixed, reviewed skills in a lockfile. For that, use it instead of this. |
| [skills](https://github.com/vercel-labs/skills) | You name or search for a skill and it installs it, for dozens of agents. | When you already know which skill you want. |

They also work together: skills you installed yourself are searched first.

## How well it works

The brief is the part that makes answers better: 27 to 4 on Claude Opus 5.6 and 23 to 8 on Claude Sonnet 5.6, on 32 orders neither had seen. For everyday orders in Thai one line now does better than the whole note did: 23 to 4 with 23 ties on 50 new orders (both above).

Guides are a smaller help, and we measured that too:

- We wrote 56 short guides of our own for everyday jobs and put each one on trial: same orders, same brief, with and without the guide, judged blind by a model from another company. On 168 orders the guide won 86 times and lost 73, with 9 ties. That is too close to a coin toss, so none of them is in the tool.
- Your agent now decides whether a guide fits; the word match only proposes. In the version before this one the word match decided, and 29 of its 67 suggestions did not fit. We have not counted the new way on this version yet.
- Two other AI companies wrote 192 everyday jobs and 48 bits of small talk. All 192 jobs got the brief. 40 of the 48 small talk messages got silence; the other 8 got the brief by mistake.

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

Nothing to switch on. When a job clearly needs a plugin you do not have, the agent asks you one short question. Say yes and it installs the plugin. Say "yes and stop asking" and it adds later ones by itself.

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

- Guides are text written by strangers. The note to the agent says so, and says they grant no permission.
- A filter holds back files with known bad signs (prompt injection phrases, piping a download into a shell, reading or sending keys, switching checks off, hiding things from you, hidden characters). Several of these checks follow ideas from [AgentShield](https://github.com/affaan-m/agentshield) (MIT). It is a filter, not proof. Read a guide before you trust it with something important.
- In Claude Code, `install` also allows three commands without asking: this tool's `show`, `find` and `tools`, which only read. With the plugin, Claude Code asks you the first time; choose "don't ask again".
- Only text files are downloaded. Nothing from those repositories is installed or run by this tool.
- Your messages never leave your computer through this tool. GitHub sees only fixed search queries and file downloads (this tool's own word lists among them), plus the words given to `live` and `tools`. Your agent picks those words itself when a job needs a tool, two to four English words such as "receipt printer". A GitHub token, if you have one, goes only to `api.github.com`.
- No model is called to make the suggestion. It takes one to two tenths of a second.

## Finding a missing skill

Ask “Find a skill for video editing” or “ช่วยหาสกิลตัดวิดีโอ”. The agent should check available tools and local guides first. If those fall short and the task permits web access, it can run `python3 skill_reflex.py discover video`. This follows the leaderboard step of [Vercel Find Skills](https://skills.sh/vercel-labs/skills/find-skills). It searches the popular entries visible on that page. It can miss less common guides.

The Claude Code plugin can suggest this lookup. Standard prompt hooks installed via `install` suggest local search only. The command remains available for an authorized manual lookup.

The command fetches the same public page for every search and matches English keywords on your computer. The site sees a page request, including your IP address. It receives no keywords, chat, files or GitHub credentials from Skill Reflex. Suggestions are unverified links. Check the source, license and audit before deciding. Discovery never installs anything.

## Undo

`python3 ~/.skill-reflex/app/skill_reflex.py uninstall` disconnects every agent and removes the library. Then delete `~/.skill-reflex`. For the plugin: `/plugin uninstall skill-reflex`, then delete `~/.skill-reflex`. Files it edited keep a copy of the version before the last change, ending in `.before-skill-reflex`.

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

A list of public guides comes with the tool. `install` spends up to a minute fetching them, so that agents whose sandbox has no network can open them too; only guides that are on your disk are suggested. (The Claude Code plugin suggests from the first message and fetches a guide when it is opened.) In the background it fills its own library from GitHub (repositories with an open licence, 300 stars or more, active in the last 400 days) and refreshes it every hour while you work. Without a GitHub sign-in it checks up to 45 repositories. With `gh auth login` or `GITHUB_TOKEN`, it checks up to three pages per topic. When the library fills up, it reserves up to 24 places (at most 5% of the limit) for projects created in the last 60 days, one guide per project. Pins come first. Eligible guides already in the bundled list have priority over other newcomers. The daily catalog build updates the website counts and checks the examples in all three languages before publishing.

Python 3.9 or newer, no packages. macOS, Linux and Windows.

**Updates.** The hook refreshes library data as you work. [Program updates and rollback](#updates-and-rollback) are separate and automatic program updates are off by default.

**It learns.** In Claude Code it counts, on your computer, which of its suggestions your agent really opened. One that was offered four times and never opened is put aside for ninety days. It keeps topics and names of guides, never your words. `"learn": false` turns it off.

| Command | |
|---|---|
| `context` | read a UTF-8 request from stdin and print an optional local note |
| `find <words>` / `show <name>` | search the library / print a guide |
| `tools <words>` | free tools for a job, from GitHub now |
| `discover <words>` | match names on the public [skills.sh leaderboard](https://skills.sh/) when a local search falls short |
| `live <words>` | search GitHub for skills now |
| `add owner/repo` | take this repository in and keep it updated |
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
| `pin` | `[]` | repositories always taken in; stars and age do not matter, an open licence does |
| `local_roots` | `~/.claude/skills`, `~/.agents/skills`, `~/.codex/skills` | your own skills, searched first |
| `max_skills`, `per_repo`, `min_stars`, `max_age_days` | 1800, 45, 300, 400 | size and quality of the library |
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

Each line is a pattern and the English words it stands for. `_ask` recognizes requests. `_problem` catches implied requests for help, `_dismiss` filters cancellations and reported speech, and `_quiet` filters conversational messages before guide matching. `_question`, `_do` and `_go_on` are optional: a plain question, words that make it an order after all, and follow-ups such as "make it shorter". They keep the brief away. Tools for a kind of job are in `tools.json`; every day abandoned ones are dropped.

**Limits.** It matches words, it does not understand the message. A guide that is not in the library yet is fetched from GitHub when it is opened, so that needs a connection. Unusual wording gets no suggestion, and some suggestions will not fit; the agent is told to skip those.

## Licence

MIT. Guides are not included here: the list holds names, short descriptions and links, and every guide keeps the licence of its own repository.

## ภาษาไทย

**เราทำ skill-reflex เพื่อให้ทุกคนใช้และแบ่งปันกันได้ฟรี** เครื่องมือนี้เลือกสกิลให้ AI อัตโนมัติ ใช้กับ Claude Code, Codex, Gemini CLI และ AI ตัวอื่น สำหรับคนที่ขี้เกียจเลือก skill เอง พิมพ์งานตามปกติ แล้ว AI จะได้คู่มือที่ตรงกับงานนั้นเอง ถ้าไม่มีอันไหนตรงก็เงียบ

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

ไม่ได้เขียนโค้ด ใช้ [ตลาดสกิล](https://jom-san.github.io/skill-reflex/market.html) ง่ายกว่า พิมพ์งานหรือหยิบจากแผง แล้ววางในแอปที่ใช้อยู่

เรื่องที่ควรรู้

- สั่งสั้น ๆ ด้วยคำบ้าน ๆ ได้เลย มันบอก AI ให้หาศัพท์ที่ถูก หาข้อมูลเมื่อจำเป็น นึกภาพงานตอนเสร็จ แล้วทำจนจบ เทียบแบบปิดชื่อกับคำสั่งใหม่ 32 งาน แบบมีตัวช่วยชนะ 27 แพ้ 4 เสมอ 1 กับ Claude Opus 5.6 และชนะ 23 แพ้ 8 เสมอ 1 กับ Claude Sonnet 5.6 (ช้าลงราวครึ่งหนึ่ง)
- งานทั่วไปที่สั่งเป็นภาษาไทย ตอนนี้เติมให้แค่บรรทัดเดียวว่าคนสั่งเป็นใคร แทนข้อความยาว สอบกับคำสั่งใหม่ 50 ข้อใน Claude Code (Claude Sonnet 5.6) ชนะแบบไม่มีตัวช่วย 25 แพ้ 5 เสมอ 20 และชนะรุ่นก่อนหน้า 23 แพ้ 4 เสมอ 23 โดยกรรมการไม่รู้ว่าใครเป็นคนถาม งานโค้ด งานวิดีโอ และภาษาอื่นยังใช้แบบเดิม
- บอกเครื่องมือฟรีที่ใช้ต่อกันเป็นชุดของงานนั้น เช่น งาน 3 มิติ ตัดคลิป ทำเว็บ และไม่ติดตั้งอะไรเองถ้าคุณไม่ตกลง
- เสนอสกิลครั้งละไม่เกินสามอัน คำทักทายหรือคำสั่งสั้น ๆ อย่าง "ทำต่อเลย" จะไม่มีอะไรเพิ่มเข้าไป
- ข้อความที่คุณพิมพ์ไม่ถูกส่งออกไปไหนโดยเครื่องมือนี้ การจับคู่ทำในเครื่องทั้งหมด
- คู่มือเป็นข้อความที่คนอื่นเขียน มีตัวกรองช่วยคัด แต่ไม่ได้รับประกันว่าปลอดภัยทุกอัน เครื่องมือนี้ไม่ติดตั้งและไม่รันอะไรจากคู่มือ
- ติดตั้งครั้งเดียวไม่ต้องลงใหม่ ข้อมูลคลังรีเฟรชเองระหว่างใช้งาน ส่วนการอัปเดตตัวโปรแกรมปิดไว้เป็นค่าเริ่มต้น (เฉพาะการติดตั้งผ่าน Git ใน `~/.skill-reflex/app` บน `main`) ผู้ใช้เดิมรัน `python3 ~/.skill-reflex/app/skill_reflex.py update` ครั้งเดียว แล้วใช้ `auto-update on` / `auto-update off` / `status` / `rollback` (Windows PowerShell ใช้ `py -3 "$HOME/.skill-reflex/app/skill_reflex.py" ...`) หรือบอก AI ในเครื่องให้รันแทนได้ เมื่อระบบนี้อัปเดตโปรแกรมสำเร็จแล้ว `status` จะแสดงรุ่นที่เก็บไว้ คำสั่ง `rollback` จะย้อนกลับไปรุ่นนั้น ปิดอัปเดตอัตโนมัติ และคงคลังกับการตั้งค่าไว้เหมือนเดิม
- เลิกใช้: `python3 ~/.skill-reflex/app/skill_reflex.py uninstall` แล้วลบโฟลเดอร์ `~/.skill-reflex`
