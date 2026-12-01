# HireReady

Benchmark and refine your resume against peers at a similar career stage.

## Copy and paste to get started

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

1. The assistant records what a recruiter sees in the original resume.
2. It checks what can be extracted in reading order and flags parsing or
   role-match issues. A job posting is optional; supplying one helps ground a
   posting-specific comparison. No resume is sent to a third-party scanner.
3. It researches verified peers, audits every bullet, and asks targeted
   questions about existing experience. With fewer than 50 verified peers, it
   withholds percentiles. The public sample never establishes population cutoffs.
4. It delivers a downloadable HTML report with ATS findings, market comparisons,
   the bullet audit and sources. Open it in your browser; it needs no hosting
   or network assets. The ATS findings are not an employer's actual ATS score.
5. Say “export now” at any point to receive a separately editable Word resume
   using confirmed details. The workflow rechecks the exported text order.

For a quick edit, ask “Use `$benchmark-resume` to refine this bullet for [role]”
and paste the bullet. A focused edit does not require market research.

[Full skill instructions](skills/benchmark-resume/SKILL.md)
