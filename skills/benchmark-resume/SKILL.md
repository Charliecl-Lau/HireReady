---
name: benchmark-resume
description: HireReady helps with resumes and job applications. Use it to benchmark a resume against documented peers, rewrite or tailor a resume or a single bullet through a short evidence interview, or prepare and autofill job applications that the user submits. Each feature works alone, in English, Traditional Chinese or Simplified Chinese. Also use it to show the HireReady playbook or quick start, set up a saved profile, resume a paused revision or package an application for another agent.
metadata:
  version: "2.0.0"
---

## Choose the feature

HireReady has three equal features. Each one works without the others. Read [the shared rules](common.md) first, then open the feature the user asked for. When the first message already identifies a feature, start it directly.

| What the user wants | Feature |
| --- | --- |
| “How competitive am I?”, a market comparison or a benchmark report | Resume Benchmark: [benchmark.md](benchmark.md) |
| “Improve my resume”, “Improve this bullet”, “Tailor this to the attached job” | Resume Rewrite: [interview.md](interview.md), then [revision.md](revision.md) |
| “Help me apply to this job”, “Prepare this application”, “Find suitable jobs” | Auto Apply: [auto-apply.md](auto-apply.md) |

If the request does not identify a feature, show the Quick start section of [the playbook](playbook.md) and let the user choose. An attached resume on its own does not identify one. Give the three features equal weight. In Chinese, call them 履歷市場比較, 履歷改寫 and 協助求職申請, or 简历市场对比, 简历改写 and 协助求职申请.

| Other requests | What to do |
| --- | --- |
| “Show me the HireReady playbook”, “What can HireReady do?”, “How do I use this?” | Answer from [the playbook](playbook.md). Show the whole guide when they ask for the playbook, or the section that answers a narrower question. |
| “Set up my profile” | Follow Saved profile in [the shared rules](common.md). |

- Run peer benchmarking only when the user explicitly asks for it. Resume Rewrite and Auto Apply proceed without a report and reuse one when it is available.
- A resume with a posting and a request to apply goes straight to Auto Apply for that posting. A resume with a posting and a request to tailor goes to Resume Rewrite. If a master resume exists, make a job copy as [revision.md](revision.md) describes, with no interview.
- The first full-resume rewrite builds the master resume. It starts with the format question, then the evidence interview. A single bullet goes straight to the interview.
- **Before you send any resume file**, [the checker](scripts/check_resume.py) must print `RESULT: PASS` for that file. If it fails, repair the bullets it lists and run it again. The stop rule in [revision.md](revision.md) has the details.
- Older reports and prompts use phase numbers. Treat “Start Phase 1” as Resume Benchmark, “Start Phase 2” as Resume Rewrite, and “Start Phase 3” or “Prepare this for my Dot” as Auto Apply.

Ask for a resume only when the requested work needs one and it is missing or unreadable. A single bullet is enough for a focused edit.

## When the user asks you to install HireReady

Follow [For agents](https://github.com/Charliecl-Lau/HireReady#for-agents) in the README. It covers checking for an existing copy, installing, updating and verifying.

**Always show the Quick start section of [the playbook](playbook.md) in the user’s language, in the same reply and before asking for a restart.** It may be the only guide they see. Then continue with any task they included, or wait for them to choose.
