# Resume Market Benchmark

## Copy and paste to get started

```text
Install the Resume Market Benchmark skill and use it to benchmark my resume.

Target role: [job title]
Location: [city, region, or remote]
Resume: [attach your PDF or Word resume]
```

If the skill is already installed, the assistant can use it directly. If your
client cannot install from a chat prompt, install the bundled skill once, then
use the same prompt. In Codex, copy the entire `skills/benchmark-resume` folder
into your personal `.agents/skills/` directory as in the previous version, or
into the project's `.agents/skills/` folder for project-only use. Start a new
session and invoke `$benchmark-resume`. Keep its bundled assets alongside
`SKILL.md`.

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
