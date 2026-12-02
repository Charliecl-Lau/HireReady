# HireReady

Benchmark and refine your resume against peers at a similar career stage.

## Use on the web

| Website | Set up HireReady |
| --- | --- |
| [Claude](https://claude.ai/) | Download the [Claude skill ZIP](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.zip). With code execution enabled, open the skills manager, choose **Upload a skill**, select the ZIP and enable it. [Claude setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| [Gemini](https://gemini.google.com/) | Create a Gem named **HireReady**. Download the [workflow file](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.txt) and add it under **Knowledge**. For instructions, enter “Follow the HireReady workflow in your knowledge file when reviewing the resume attached in chat.” Save and open the Gem. [Gem setup guide](https://support.google.com/gemini/answer/15146780) |
| [Grok](https://grok.com/) | Download the [workflow file](https://github.com/Charliecl-Lau/HireReady/raw/refs/heads/main/web/HireReady.txt). Attach it alongside your resume in a Grok chat. Include the workflow file again when starting a fresh chat. [Grok file uploads](https://docs.x.ai/grok/faq) |

Attach your resume in the conversation and send:

> Use HireReady to compare my resume with peers at my career stage and help me improve it.

Browsing and file export depend on the tools available in the conversation. To refresh your website setup after a skill update, download the current file and replace the previous copy.

## Start in a local agent

Attach your PDF or Word resume and send this prompt to your agent.

```text
Install HireReady from the GitHub repo Charliecl-Lau/HireReady. Compare my attached resume with peers at my career stage and help me improve it.
```

## Install in your agent

From a downloaded or cloned copy of HireReady, run the command for your agent. The Python 3 installer copies the skill and report template into your personal skills folder. It reports an existing installation before writing.

| Agent | Install | Start a review |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python install.py claude` | Run `/benchmark-resume` with your resume file path. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `python install.py gemini` | Run `/skills reload`, then ask Gemini to use benchmark-resume on your resume file. |
| [Grok Build](https://docs.x.ai/build/features/skills-plugins-marketplaces) | `python install.py grok` | Start a session and run `/benchmark-resume` with your resume file path. |
| Codex | Copy `skills/benchmark-resume` into `~/.agents/skills/`. | Start a session and invoke `$benchmark-resume`. |

Gemini CLI also supports direct installation from GitHub with `gemini skills install https://github.com/Charliecl-Lau/HireReady.git --path skills/benchmark-resume`.

## What happens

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

Say “export now” at any point to receive an editable Word resume using
confirmed details. HireReady rechecks the exported text order.

For a quick edit, ask “Use `$benchmark-resume` to refine this bullet for [role]”
and paste the bullet. A focused edit does not require market research.

[Full skill instructions](skills/benchmark-resume/SKILL.md)
