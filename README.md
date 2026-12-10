# HireReady

HireReady compares your resume with peers at your career stage, reviews each bullet, and helps you turn the feedback into an editable Word resume.

[Try in chat](#try-in-chat) · [Install the skill](#install-hireready) · [Review a resume](#phase-1--report) · [Rewrite](#phase-2--resume-rewrite) · [Autofill applications](#phase-3--application-autofill) · [For agents](#for-agents)

<a id="muse-chat-setup"></a>

## Try in chat

Open [ChatGPT](https://chatgpt.com/) and attach your PDF or Word resume. Paste this request for a one-time review.

```text
Read the HireReady workflow at
https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady.txt
and use it to review my attached resume. If you cannot open the link, ask me
to attach HireReady.txt. Give me the HTML report and pause for my review.
```

If the chat cannot open the link, [download HireReady.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady.txt) and attach it. For saved setups, see [Claude, Gemini, and Grok](#use-on-the-web).

## Install HireReady

Choose [Codex](#codex), [Claude Code](#claude-code), or [Gemini CLI](#gemini-cli). For Grok Build, Muse Code, or setup without `npx`, use [manual installation](#manual-installation).

Open a terminal with [Node.js and npm](https://nodejs.org/en/download) installed. Run **one** command for your agent. The [Vercel Skills CLI](https://github.com/vercel-labs/skills) installs the `benchmark-resume` skill. The `--global` flag makes it available across projects for your user account. Review any prompts before confirming. With telemetry enabled, the CLI reports aggregate installs to [skills.sh](https://skills.sh/docs/faq).

### Codex

```sh
npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent codex --global
```

### Claude Code

```sh
npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent claude-code --global
```

### Gemini CLI

```sh
npx skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent gemini-cli --global
```

## Phase 1 — Report

Start a new chat in your agent. Attach your PDF or Word resume or provide its file path. Include a job posting if you have a target role. Paste this into the chat:

```text
Use HireReady (benchmark-resume) to compare my resume with peers at my career stage.
Give me an HTML report with a market assessment and a bullet-by-bullet audit.
Pause so I can review the report before we revise my resume.
```

## Phase 2 — Resume Rewrite

Start here in a fresh chat with your resume or a single bullet. A target posting and a previous audit are optional.

> Start Phase 2. Start with the bullet where one more fact would make the biggest difference. Ask me one question at a time about my responsibility, decisions and results. Keep the confirmed details for the rewrite.

When you’re ready for the rewrite, ask:

> Rewrite my resume using my resume and the facts I confirmed. Export the editable Word file.

You can request a rewrite or export at any point, including during the interview.

## Phase 3 — Application Autofill

After the report or a later revision, return to the same HireReady chat and ask:

> Prepare this for my Dot

You can also say **Start Phase 3**. Open the application profile prefilled from your resume, review the details, fill in any remaining questions you choose, and select **Save an editable copy**. Everything you enter stays local. You can share the saved profile separately with Dot if you choose.

Download `HireReady-Dot.zip` and attach it in Dot, Muse, Grok or another personal agent with the message “Open the attached ZIP and follow Start with Dot.txt.” The ZIP contains your latest accepted resume (or the original), the HTML report and any local assets, an application brief with your confirmed facts and corrections, and the starter prompt. The receiving agent finds open roles, tailors a separate resume for the jobs you select, and autofills supported employer forms for your review. The agent holds each application for review. It returns the filled form to you with a reminder to review it and submit manually.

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

The default target is 50 verified unique candidates. To expand the comparison, ask “Benchmark my resume against 100 verified peers.” Name the city or hiring region where you want to work. HireReady starts there across several universities. If you give only a resume, it uses your current location or campus as a stated assumption and asks when the location is unclear. Nearby cohorts enter the local comparison when there is evidence they compete for the same opportunities. Other regional peers appear separately. For example, a Taipei student targeting Singapore gets a Singapore benchmark. The report shows how many peers from each cohort had enough individual evidence to score. It gives a within-sample percentile once the broad comparison meets its coverage checks and includes at least 45 rankable peers. Extra searches for high-performing students supply a separate competitive comparison. Phase 2 remains available when benchmark coverage falls short.
Public profiles provide context for estimates. The HTML opens locally in your
browser, and resume parsing happens locally without a third-party ATS service.

For a quick edit, ask “Use `$benchmark-resume` to refine this bullet for [role]”
and paste the bullet. A focused edit does not require market research.

## For agents

Start with the [skill instructions](skills/benchmark-resume/SKILL.md). Follow the workflow the user requested. If you can only open web links, use the plain-text version in the same row.

| User request | Skill workflow | Plain text |
| --- | --- | --- |
| Compare my resume and return an HTML report | [Benchmark and audit](skills/benchmark-resume/benchmark.md) | [HireReady.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady.txt) |
| Help me find evidence for a bullet | [Interview](skills/benchmark-resume/interview.md) | [HireReady-interview.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-interview.txt) |
| Rewrite my resume or export a Word file | [Revision](skills/benchmark-resume/revision.md) | [HireReady-revision.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-revision.txt) |
| Prepare my application package for Dot | [Dot handoff](skills/benchmark-resume/dot.md) | [HireReady-dot.txt](https://raw.githubusercontent.com/Charliecl-Lau/HireReady/main/web/HireReady-dot.txt) |

Pause after the report. A direct rewrite request can skip the interview. Prepare the Dot package only when asked. Run installation commands only if the user explicitly requests installation.

## Manual installation

Download and extract the [HireReady ZIP](https://github.com/Charliecl-Lau/HireReady/archive/refs/heads/main.zip). Open a terminal in the folder containing `install.py` for the Python 3 commands, or copy the full skill folder as shown below.

| Agent | Install | Start a review |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python install.py claude` | Run `/benchmark-resume` with your resume file path. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `python install.py gemini` | Run `/skills reload`, then ask Gemini to use benchmark-resume on your resume file. |
| [Grok Build](https://docs.x.ai/build/features/skills-plugins-marketplaces) | `python install.py grok` | Start a session and run `/benchmark-resume` with your resume file path. |
| [Muse Code](https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/) | Copy `skills/benchmark-resume` into `~/.agents/skills/`. | Run `muse skills list` to verify installation, then ask Muse Code to use benchmark-resume with your resume. |
| Codex | Copy `skills/benchmark-resume` into `~/.agents/skills/`. | Start a session and invoke `$benchmark-resume`. |

Gemini CLI also supports direct installation from GitHub with `gemini skills install https://github.com/Charliecl-Lau/HireReady.git --path skills/benchmark-resume`.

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
