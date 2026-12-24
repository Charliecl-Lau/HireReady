# HireReady

HireReady helps you see where your resume stands, improve it, and apply for jobs. It has three features, and each one works on its own.

| Feature | Ask for it | What you get |
| --- | --- | --- |
| [**Resume Benchmark**](#resume-benchmark) | “How competitive am I?” | A report comparing you with documented peers, with a parsing check and a review of each bullet |
| [**Resume Rewrite**](#resume-rewrite) | “Improve my resume.” or “Improve this bullet.” | An editable Word resume based on facts you confirm, or a revised bullet in chat |
| [**Auto Apply**](#auto-apply) | “Help me apply to this job.” | A private application for you to approve, then a filled-in form where supported. **You submit it yourself.** |

Write in English, 繁體中文 or 简体中文. The [playbook](skills/benchmark-resume/playbook.md) walks through each feature, with examples and fixes for common problems.

## Install

Send this to your agent, such as Claude Code, Codex, Gemini CLI, Grok Build or Muse Code:

```text
Install HireReady from https://github.com/Charliecl-Lau/HireReady using the setup steps for your platform. Check that it loads, then show me its quick start so I know what I can ask for.
```

Your agent installs it and shows you what you can ask for. You can add your task to the same message. Later, say “Show me the HireReady playbook” whenever you want the guide. To install it yourself, see [setup by platform](#setup-by-platform).

<a id="muse-chat-setup"></a>

## Try in chat

No installation is needed. Open [ChatGPT](https://chatgpt.com/) or another chat that accepts files, attach your resume and paste one of these.

**Resume Benchmark**

```text
Read https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady.txt
and use it to benchmark my attached resume. If you cannot open the link, ask me to attach the file.
```

**Resume Rewrite**

```text
Read https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-rewrite.txt
and use it to improve my attached resume. If you cannot open the link, ask me to attach the file.
```

**Auto Apply**

```text
Read https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-auto-apply.txt
and use it to help me apply to the attached job. If you cannot open the link, ask me to attach the file.
```

If the chat cannot open the link, download the file from the same address and attach it. What the chat can deliver depends on its own browsing and file tools.

## Resume Benchmark

Attach your resume and name a role or city if you have one in mind. HireReady checks how the file parses, compares it with people at your career stage in that hiring market, and reviews current postings. The default target is 50 peers. Ask for a larger number if you want one.

Every report includes a score, your rank in the sample and an estimated percentile. The estimate shows its range, how many people were compared and a confidence label. It rests on public profiles and has not been calibrated against hiring outcomes, so treat it as a guide and not a prediction.

The benchmark runs only when you ask for it. It takes much longer than the other features.

## Resume Rewrite

Attach your resume, or paste one bullet. Add a posting to tailor it. HireReady asks one question at a time about your part, your decisions and the results, because the best evidence is often missing from the page. Say “skip the interview” to go straight to a draft.

HireReady first asks which format you want. Keep your current one, or use the HireReady template.

Each bullet should be one sentence on one line. Before you get the file, [a script](skills/benchmark-resume/scripts/check_resume.py) measures every bullet and the page format, and the agent repairs whatever fails. You also see the evidence for the main changes. Your original file stays as it is.

The version you accept becomes your master resume, so you do the interview once. If you edit it yourself, your version becomes the master.

## Auto Apply

For each job, HireReady copies your master resume and changes only the keywords to match the posting. Your format and experience stay the same.

Attach your resume and a posting, or describe the jobs you want. HireReady prepares the answers privately and lists what is missing. Review the applications and approve the ones you want, together if you like. It then fills in those forms if your agent has a browser that supports it.

You review each form and submit it yourself. HireReady stops for sign-ins, CAPTCHAs, consent and voluntary questions. If your agent cannot fill in forms, you get the finished resume and answers, or a package for an agent that can. No employer site has been tested yet. See [what has been tested](skills/benchmark-resume/playbook.md#what-has-been-tested).

## Your information

The profile is an optional file, `My application profile.md`, that saves your details and confirmed facts for all three features. Say “Set up my HireReady profile” to fill it in with [a form in your browser](skills/benchmark-resume/assets/application-profile.html) or in chat. The form saves a short Markdown file, so your agent reads about one page of text each time.

The form sends nothing. The file is readable text with no password. When an agent reads it, or reads your resume, that agent’s provider processes the contents. Voluntary answers and countries you deselect go to a separate `My private answers.md` that you keep to yourself.

HireReady does not send your resume to a third-party ATS scanner.

## For agents

Start with [SKILL.md](skills/benchmark-resume/SKILL.md). If you can only open web links, use the plain-text file for the feature the user asked for.

| Feature | Skill files | Plain text |
| --- | --- | --- |
| Resume Benchmark | [benchmark.md](skills/benchmark-resume/benchmark.md) | [HireReady.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady.txt) |
| Resume Rewrite | [interview.md](skills/benchmark-resume/interview.md), then [revision.md](skills/benchmark-resume/revision.md) | [HireReady-rewrite.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-rewrite.txt) |
| Auto Apply | [auto-apply.md](skills/benchmark-resume/auto-apply.md) | [HireReady-auto-apply.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-auto-apply.txt) |

When the user asks you to install HireReady:

1. Check for an existing copy with `npx skills list --global`, or look for `benchmark-resume` in your skills folder. Compare the version at the top of its SKILL.md with the [published one](skills/benchmark-resume/SKILL.md). A copy without a version is older than 2.0.0.
2. If it is missing, run the command for your platform below. Write `npx --yes skills add …` and end it with `--yes`, so that neither prompt waits for an answer. If Node.js is missing, use [Without npx](#without-npx), or copy `skills/benchmark-resume` from the ZIP into your skills folder if Python is missing too. If the installed copy is outdated, tell the user and offer to update it.
3. Load the skill and name its version. If a restart is needed, tell the user the exact step and that loading is not verified yet.
4. **In the same reply, show the user the [Quick start](skills/benchmark-resume/playbook.md#quick-start) in their language**, even if they asked only for an installation or named one feature. Many users arrive from a shared prompt and never open this page. Show it before asking for a restart, and give the exact words to start HireReady on your platform.
5. Continue with the user’s task, or let them choose one of the three features. Do not start a benchmark by default.

Install only when the user asks. A request to review a resume is not a request to install.

## Setup by platform

With [Node.js](https://nodejs.org/en/download), the [Vercel Skills CLI](https://github.com/vercel-labs/skills) installs HireReady for your user account. Add `--yes` to run without prompts. With telemetry on, the CLI reports aggregate installs to [skills.sh](https://skills.sh/docs/faq).

| Agent | Command |
| --- | --- |
| Claude Code | `npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent claude-code --global` |
| Codex | `npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent codex --global` |
| Gemini CLI | `npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent gemini-cli --global` |

To update, run `npx skills update benchmark-resume --global`.

### Without npx

Download and extract the [HireReady ZIP](https://github.com/Charliecl-Lau/HireReady/archive/refs/heads/main.zip). In the folder with `install.py`, run the command for your agent.

| Agent | Install | Then |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python install.py claude` | Run `/benchmark-resume`. |
| [Codex](https://github.com/openai/codex) | `python install.py codex` | Start a session and use `$benchmark-resume`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `python install.py gemini` | Run `/skills reload`. |
| [Grok Build](https://docs.x.ai/build/features/skills-plugins-marketplaces) | `python install.py grok` | Start a session and run `/benchmark-resume`. |
| [Muse Code](https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/) | `python install.py muse` | Run `muse skills list` to confirm. |

Add `--check` to see the installed version. Add `--update` to replace an existing copy and keep a backup.

### Websites

| Website | Setup |
| --- | --- |
| [Claude](https://claude.ai/) | Download the [skill ZIP](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.zip). With code execution on, open the skills manager, choose **Upload a skill** and enable it. [Guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| [Gemini](https://gemini.google.com/) | Create a Gem named **HireReady** and add the three plain-text files above under **Knowledge**. For instructions, enter “Use HireReady.txt for benchmarks, HireReady-rewrite.txt for resume or bullet edits, and HireReady-auto-apply.txt for applications. If my request is unclear, let me choose.” [Guide](https://support.google.com/gemini/answer/15146780) |
| [Grok](https://grok.com/) | Attach the plain-text file for your feature with your resume. Attach it again in each new chat. [File uploads](https://docs.x.ai/grok/faq) |

After an update, download the current files and replace your copies.

## Development

Edit the files in `skills/benchmark-resume`, then rebuild the downloads.

```sh
python web/build.py
```
