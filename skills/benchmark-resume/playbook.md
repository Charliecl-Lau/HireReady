# HireReady playbook

## Quick start

HireReady does three things, and you can start with any of them. Attach your resume and say what you want:

| Feature | Say something like | What you get |
| --- | --- | --- |
| **Resume Benchmark** | “How competitive am I for data roles in Toronto?” | A report comparing you with similar people, with a review of each bullet. This one takes the longest. |
| **Resume Rewrite** | “Improve my resume.” “Improve this bullet: …” “Tailor my resume to this job: …” | An editable Word resume, or a better bullet in chat |
| **Auto Apply** | “Help me apply to this job: …” “Find suitable jobs.” | Your answers and resume prepared, and the form filled in where your agent can. You review and submit it. |

Two more things you can say at any time:

- “Set up my HireReady profile” saves your details once, so you don’t repeat them. It is optional.
- “Show me the HireReady playbook” opens the full guide.

In a new chat, start with “Use HireReady to…”. In Claude Code you can also type `/benchmark-resume`, and in Codex `$benchmark-resume`. You can write in English, 繁體中文 or 简体中文. Your resume keeps its own language unless you ask to change it.

**What would you like to do first?**

## Resume Benchmark

1. Attach your resume. HireReady confirms the market if it is unclear.
2. It checks how the file parses, then researches comparable people and current postings.
3. You receive the report and decide what to do next.

Every report has a score, your rank in the sample and an estimated percentile. The estimate shows how many people were compared and how confident it is. With a small sample, treat it as a rough guide. It does not predict whether you will be hired.

## Resume Rewrite

1. Attach your resume or paste a bullet. Add a posting to tailor it.
2. Choose to keep your current format or use the HireReady template. A single bullet skips this step.
3. Answer one question at a time about your own part, your decisions and the results. Say “skip the interview” if you want to go straight to the draft, or “that’s enough” to stop partway.
4. HireReady measures every bullet in the finished Word file and repairs any that run over. Each bullet should be one sentence on one line. A bullet that needs two lines has to fill at least 70% of the second.
5. Review the changes and the evidence for each one. Your original file is not changed.
6. The version you accept becomes your **master resume**. You do the interview once, not for every job.

**Not happy with it? Edit the Word file yourself.** Your edited version becomes the master, and HireReady keeps your wording. Attach it, or save it in the same folder and say “Use this as my master resume”.

> **You:** Improve this bullet: “Helped automate weekly reports.”
> **HireReady:** Which part did you build yourself?
> **You:** A Python script that flags missing and duplicate invoice IDs. My teammate built the dashboard.
> **HireReady:** How many reports has it been used on?
> **You:** Four weekly reports. I didn’t measure time saved.
> **HireReady:** “Built a Python CSV validator that flagged missing and duplicate invoice IDs for four weekly reports.”

This example is fictional.

## Auto Apply

1. Attach your resume and the posting, or describe the jobs you want.
2. HireReady copies your master resume for each job and updates only the keywords to match the posting. Your format and experience stay the same. If you have no master yet, it asks once whether to use your current resume or improve it first.
3. HireReady prepares the answers privately and lists anything missing.
4. **You review and approve.** You can approve several applications together. Nothing goes to an employer before this.
5. HireReady fills in the approved forms where your agent supports it, and checks the fields and the attached file.
6. **You review each form and submit it yourself.**

If the job, resume or an answer changes after you approve, HireReady asks again for that application. It stops for sign-ins, CAPTCHAs, legal consent and voluntary questions.

| Status | What it means for you |
| --- | --- |
| Prepared privately | Drafted. Nothing has been sent. |
| Needs input | Answer the listed question or complete the listed step. |
| Awaiting approval | Review it and say which applications to fill in. |
| Prefill unverified | Something was entered but could not be confirmed. Check the form. |
| Awaiting manual submission | Ready for your final review. You submit. |

## Your profile

The profile is one optional file, `My application profile.md`. All three features can use it. It holds contact details, preferences, work authorization by country and facts you confirmed in interviews.

1. Say “Set up my HireReady profile”. HireReady gives you a form to open in your browser, or writes the file with you in chat.
2. In the form, fill in what you want to reuse and choose **Save my profile**.
3. Move `My application profile.md` from your downloads to the folder with your resume. In a chat website, attach it instead.
4. HireReady reads that short file from then on, and offers to update it when you confirm something new. To edit it yourself, open it in any text editor, or choose **Load a saved profile** in the form.

The form sends nothing. The file is readable text with no password, and an agent that reads it processes its contents with that agent’s provider.

Voluntary answers, such as gender or disability, are never in the profile. The form saves them to `My private answers.md`, together with answers for countries you deselected. Keep that file to yourself and do not attach it.

If you saved a profile as an HTML file before, load it in the form and save again.

## If something goes wrong

| Problem | What to do |
| --- | --- |
| The resume is a scan or an image | Attach the Word file or a PDF with selectable text. With OCR, check names, dates and numbers. |
| The posting has no link | Send the link, or confirm the vacancy HireReady finds. |
| Two figures disagree | Say which is correct and its date. HireReady leaves it out until then. |
| Bullets wrap or the format is wrong | Say “Run the HireReady resume checker on this file and fix what fails”. Give the file and say which format you chose. |
| The agent cannot create or check a Word file | Ask for copyable text and the list of checks that were not run. |
| The agent cannot fill in forms | Use the prepared resume and answers yourself, or ask for a package for another agent. |
| You started a new chat | Say “Use HireReady to…” and attach the original resume, the latest approved version and `My application profile.md`. |
| The agent does not recognize HireReady | Restart it or start a new session. If that does not help, install it again with the prompt below. |
| The agent behaves like an older version | Ask which HireReady version it loaded, then ask it to update. |

## Share it or install it somewhere else

Send this to another agent, or to a friend:

```text
Install HireReady from https://github.com/Charliecl-Lau/HireReady using the setup steps for your platform. Check that it loads, then show me its quick start so I know what I can ask for.
```

If the agent cannot install skills, use the [chat version](https://github.com/Charliecl-Lau/HireReady#try-in-chat). To update, say “Update HireReady to the latest version”.

## What has been tested

| Capability | Status |
| --- | --- |
| Profile: country questions, saving and loading the Markdown file, older copies, private answers | Automated tests in Chrome |
| Word template | Rendered in Word and LibreOffice |
| Bullet checker | Line breaks compared with Microsoft Word in seven fonts, English and Chinese. Close calls in Chinese can differ by a character. |
| Form filling | Not tested on an employer site. |
| Full 50-peer benchmark and repeated sessions in each supported agent | Not tested for this version |
| Percentile estimate | Not calibrated against a known population |

Installing HireReady does not give an agent a browser or file tools. What it can do depends on the agent you use.
