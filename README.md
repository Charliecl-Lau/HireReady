# Resume Market Benchmark

“Helped build the reporting pipeline” leaves a hiring manager guessing about the work. In an illustrative interview, the candidate explains that they traced duplicate records to retries and changed how the importer handled repeated events. The revised bullet reads: “Traced duplicate records to retried imports and updated the importer to handle repeated events.” No invented metric is needed. The question that uncovered the contribution was “What went wrong on a real run, and which part did you change?”

## Try it

Open [the skill prompt](skills/benchmark-resume/SKILL.md) and use it in an assistant with web research and Word document creation. In a Codex project, copy the benchmark-resume directory under .agents/skills/ and invoke $benchmark-resume.

- **Fix a bullet.** Paste one bullet and the target role. The assistant records its first reading, asks about the detail that would change the edit, and shows the original and revised wording.
- **Benchmark a resume.** Attach a resume and optionally name a role, location or company. The assistant researches at least 50 verified peers before estimating percentiles. Each employer judgment reports how many actually matched the market and how many had a verified outcome. Sparse evidence can still leave a judgment unresolved.

The full report covers market position, tiers, a weighted scorecard, employer fit, every bullet, project selection, prioritized edits, the reference database and limitations. Interview answers can update the underlying assessment while the original first read remains available for comparison. Say “export now” to receive an editable Word resume based on the confirmed material when a resume has been supplied.

Public career histories form a selected sample. Estimated tiers are recruiter judgments, and a completed interview can still leave some qualifications unknown.
