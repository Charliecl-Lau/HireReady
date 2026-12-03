# HireReady

HireReady compares your resume with peers at your career stage, then helps you turn the review into an editable Word resume.

## Phase 1 — Install HireReady and benchmark your resume

Open Codex, Claude Code, Gemini CLI, or Grok Build. Attach your PDF or Word resume, or give the agent its file path. Paste this into the chat:

```text
Install HireReady for this agent. Choose your command and run it for me.

Codex: npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent codex --global --yes
Claude Code: npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent claude-code --global --yes
Gemini CLI: npx --yes skills add Charliecl-Lau/HireReady --skill benchmark-resume --agent gemini-cli --global --yes

For Grok Build, or if npx is unavailable, follow the manual installation instructions at https://github.com/Charliecl-Lau/HireReady#manual-installation.

Use it to benchmark my resume against peers at my career stage.
Give me the HTML report with the market assessment and bullet-by-bullet audit.
Pause there so I can read it before we revise my resume.
```

If you have a particular job in mind, include the posting with your resume.

## Phase 2 — Revise your resume through questions

After reading the report, paste this into the same chat:

```text
Use the audit to help me revise my resume. Start with the bullet where more
detail would make the biggest difference. Ask me one question at a time about
what I did and what changed. After each answer, show me the original bullet
and your suggested rewrite so I can confirm or correct it before we move on.
```

When you’re ready, type **export now** to get an editable Word resume using the details you’ve confirmed. You can export partway through the questions.

## See a sample review

[![Fictional market assessment showing why a weekly reporting bullet leaves ownership and impact unclear.](examples/market-assessment.png)](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/examples/sample-review.html)

[Download the sample report](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/examples/sample-review.html) and open it in your browser to explore both tabs.

| | Example from the revision chat |
| --- | --- |
| **Original bullet** | Helped improve weekly reporting. |
| **HireReady asks** | What did you personally change, and how did it affect the person preparing the report? |
| **Candidate answers** | I wrote a Python script that merged four CSVs. Our coordinator went from spending two hours each Friday to about 15 minutes. |
| **Suggested rewrite** | Wrote a Python script to merge four CSVs, cutting weekly report preparation from two hours to about 15 minutes. |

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

HireReady withholds percentiles when fewer than 50 peers can be verified.
Public profiles provide context for estimates. The HTML opens locally in your
browser, and resume parsing happens locally without a third-party ATS service.

For a quick edit, ask “Use `$benchmark-resume` to refine this bullet for [role]”
and paste the bullet. A focused edit does not require market research.

[Full skill instructions](skills/benchmark-resume/SKILL.md)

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
| Codex | Copy `skills/benchmark-resume` into `~/.agents/skills/`. | Start a session and invoke `$benchmark-resume`. |

Gemini CLI also supports direct installation from GitHub with `gemini skills install https://github.com/Charliecl-Lau/HireReady.git --path skills/benchmark-resume`.

## Use on the web

| Website | Set up HireReady |
| --- | --- |
| [Claude](https://claude.ai/) | Download the [Claude skill ZIP](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.zip). With code execution enabled, open the skills manager, choose **Upload a skill**, select the ZIP and enable it. [Claude setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| [Gemini](https://gemini.google.com/) | Create a Gem named **HireReady**. Download the [workflow file](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.txt) and add it under **Knowledge**. For instructions, enter “Follow the HireReady workflow in your knowledge file when reviewing the resume attached in chat.” Save and open the Gem. [Gem setup guide](https://support.google.com/gemini/answer/15146780) |
| [Grok](https://grok.com/) | Download the [workflow file](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.txt). Attach it alongside your resume in a Grok chat. Include the workflow file again when starting a fresh chat. [Grok file uploads](https://docs.x.ai/grok/faq) |

Attach your resume in the conversation and send:

> Use HireReady to compare my resume with peers at my career stage and help me improve it.

Browsing and file export depend on the tools available in the conversation. To refresh your website setup after a skill update, download the current file and replace the previous copy.
