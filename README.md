# HireReady

HireReady compares your resume with peers at your career stage, then helps you turn the review into an editable Word resume.

## Phase 1 — Report

Open Codex, Claude Code, Gemini CLI, Grok Build, or Muse Code. For the Muse personal assistant from Meta, use the [Muse chat setup prompt](#muse-chat-setup). Attach your PDF or Word resume, or give the agent its file path. Paste this into the chat:

```text
Install HireReady for this agent. Follow the instructions for the agent you are running in.

Codex: npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent codex --global --yes
Claude Code: npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent claude-code --global --yes
Gemini CLI: npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent gemini-cli --global --yes

Muse Code: Download https://github.com/Charliecl-Lau/HireReady and copy the complete skills/benchmark-resume folder into ~/.agents/skills/. If a copy already exists, keep it. Confirm that muse skills list shows benchmark-resume.

For Grok Build, or if npx is unavailable for a Skills CLI command, follow the manual installation instructions at https://github.com/Charliecl-Lau/HireReady#manual-installation.

Use it to benchmark my resume against peers at my career stage.
Give me the HTML report with the market assessment and bullet-by-bullet audit.
Pause there so I can read it before we revise my resume.
```

If you have a particular job in mind, include the posting with your resume.

## Phase 2 — Audit and rewrite

After reading the audit, ask:

> Start with the bullet where one more fact would make the biggest difference. Ask me one question at a time about my responsibility, decisions and results. Keep the confirmed details for the rewrite.

When you’re ready for the rewrite, ask:

> Rewrite my resume using the audit and the facts I confirmed. Export the editable Word file.

You can request a rewrite or export at any point, including during the interview.

## Phase 3 — Dot auto apply

After the report or a later revision, return to the same HireReady chat and ask:

> Prepare this for my Dot

You can also say **Start Phase 3**. Open the application profile prefilled from your resume, review the details, fill in any remaining questions you choose, and select **Save an editable copy**. Everything you enter stays local. You can share the saved profile separately with Dot if you choose.

Download `HireReady-Dot.zip` and attach it in Dot with the message “Open the attached ZIP and follow Start with Dot.txt.” The ZIP contains your latest accepted resume (or the original), the HTML report and any local assets, an application brief with your confirmed facts and corrections, and the starter prompt. Dot finds open roles, tailors a separate resume for the jobs you select, and autofills supported employer forms for your review. The prompt stops before submission.

## Inside the benchmark report

HireReady captures a recruiter’s first read of your original resume, then
delivers a downloadable HTML report with two tabs.

- **Market assessment** opens with the estimated percentile and its uncertainty
  when the evidence supports one, then covers strengths, limitations and how well
  the resume presents your experience. It includes a local ATS parsing check,
  a peer benchmark matrix, a weighted scorecard and the reference candidates.
  The company benchmark compares your resume with current postings from at least
  10 distinct employers when enough listings are accessible. An optional target
  posting can guide the comparison.
- **Resume audit & fixes** takes you through each bullet with the original text,
  a judgment, a proposed rewrite and any detail to confirm. Rewrites preserve
  your voice and make ownership, metrics and time impact clear where supported.

A completed benchmark requires exactly 50 distinct, verified candidates. The search starts with similar schools, career paths and interests, then broadens to recent graduates, career-stage peers and same-school, same-program references as needed.
Public profiles provide context for estimates. The HTML opens locally in your
browser, and resume parsing happens locally without a third-party ATS service.

For a quick edit, ask “Use `$benchmark-resume` to refine this bullet for [role]”
and paste the bullet. A focused edit does not require market research.

[Benchmark and bullet-audit prompt](skills/benchmark-resume/benchmark.md) · [Evidence interview prompt](skills/benchmark-resume/interview.md) · [Resume revision prompt](skills/benchmark-resume/revision.md)

## Installation instructions for agents

When asked to install HireReady from this repository, use the Skills CLI for Codex, Claude Code, or Gemini CLI. Replace `AGENT_ID` with `codex`, `claude-code`, or `gemini-cli` for the current agent.

```sh
npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent AGENT_ID --global --yes
```

After installation, continue with the resume request in the same chat. For Grok Build, or if the CLI is unavailable, use the manual instructions below. The Skills CLI reports aggregate installs to [skills.sh](https://skills.sh/docs/faq) when telemetry is enabled.

## Manual installation

From a downloaded or cloned copy of HireReady, run the command for your agent. The Python 3 installer copies the skill and report template into your personal skills folder. It reports an existing installation before writing.

| Agent | Install | Start a review |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python install.py claude` | Run `/benchmark-resume` with your resume file path. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `python install.py gemini` | Run `/skills reload`, then ask Gemini to use benchmark-resume on your resume file. |
| [Grok Build](https://docs.x.ai/build/features/skills-plugins-marketplaces) | `python install.py grok` | Start a session and run `/benchmark-resume` with your resume file path. |
| [Muse Code](https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/) | Copy `skills/benchmark-resume` into `~/.agents/skills/`. | Run `muse skills list` to verify installation, then ask Muse Code to use benchmark-resume with your resume. |
| Codex | Copy `skills/benchmark-resume` into `~/.agents/skills/`. | Start a session and invoke `$benchmark-resume`. |

Gemini CLI also supports direct installation from GitHub with `gemini skills install https://github.com/Charliecl-Lau/HireReady.git --path skills/benchmark-resume`.

## Muse chat setup

Attach your resume in [Muse](https://muse.ai/) and paste this prompt:

```text
Set up HireReady for this chat. Open and read the benchmark workflow at
https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady.txt
and follow it with my attached resume. If you cannot read the workflow, ask me
to attach HireReady.txt. Give me the HTML report and pause for my review.
```

## Use on the web

| Website | Set up HireReady |
| --- | --- |
| [Claude](https://claude.ai/) | Download the [Claude skill ZIP](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.zip). With code execution enabled, open the skills manager, choose **Upload a skill**, select the ZIP and enable it. [Claude setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| [Gemini](https://gemini.google.com/) | Create a Gem named **HireReady**. Download the [benchmark prompt](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.txt) and add it under **Knowledge**. For instructions, enter “Follow the benchmark prompt for reviews. Use the interview prompt to gather evidence and the revision prompt to draft or export.” Save and open the Gem. [Gem setup guide](https://support.google.com/gemini/answer/15146780) |
| [Grok](https://grok.com/) | Download the [benchmark prompt](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.txt). Attach it alongside your resume in a Grok chat. Include the workflow file again when starting a fresh chat. [Grok file uploads](https://docs.x.ai/grok/faq) |

For Gemini, also add the [interview prompt](web/HireReady-interview.txt) and [revision prompt](web/HireReady-revision.txt) under Knowledge. For a Dot handoff, also add the [handoff prompt](web/HireReady-dot.txt) to your Gem and ask it to follow that prompt when you say “Start Phase 3” or “Prepare this for my Dot”. For Grok, attach the prompt for the current phase. In a fresh chat, supply the original resume, available audit and confirmed interview notes. The Claude ZIP includes the benchmark, interview, revision and handoff prompts.

Attach your resume in the conversation and send:

> Use HireReady to compare my resume with peers at my career stage and deliver the bullet-audit report. Pause after the report.

Browsing and file export depend on the tools available in the conversation. To refresh your website setup after a skill update, download the current file and replace the previous copy.
