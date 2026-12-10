# Phase 3 — Application Autofill

Use this handoff with Dot, Muse, Grok or another personal agent. Run this export for “Start Phase 3” or “Prepare this for my Dot” in the current HireReady conversation. The export ends when the candidate has a download link to the verified ZIP and a message to send with it. Run the job search only in the receiving agent when asked.

## Application profile

On entry, prepare a private, editable copy of [the local questionnaire](assets/application-profile.html) named `Application profile.html`. Use the latest accepted resume already in the session, falling back to the uploaded original. Apply the candidate's latest explicit corrections. If a resume is available, prefill the form before delivering it, even when the benchmark report is missing. If no readable resume is available, still prefill any confirmed target countries from onboarding.

Fill the matching fields for name, email, phone, address or location as written, LinkedIn, GitHub and skills. Keep legal and preferred names separate. Use explicitly identified names in their corresponding fields. If the resume gives only an unlabeled name, offer it in the preferred-name field as an editable suggestion and leave legal name for the candidate to confirm. Create one education entry per listed program and one work entry per listed position. Carry over the school, degree, program, employer, title, dates and responsibilities where stated. Preserve date precision, including year-only dates, and ongoing roles. Preselect all work countries the candidate specified as target locations during onboarding, including countries clearly identified by a target city or region. Apply their latest corrections. Set the matching country checkboxes to checked in the delivered HTML. Leave the selection open if the target is ambiguous or unspecified. A home address, school or former employer alone does not establish a work preference. Leave citizenship, authorization, sponsorship and voluntary self-identification for the candidate. The form displays the remaining work authorization questions only while the United States is selected.

Write the values into the controls of the private HTML copy using HTML-safe text and attribute encoding. Keep the distributed template blank. Open the generated copy and check the populated fields and entry counts against the resume. Give the candidate the download and ask them to review prefilled details, complete any remaining fields they choose, and select **Save an editable copy**. Explain that edits in the offline page stay on their device. Never ask for those answers in chat or read the saved copy into the session. Continue preparing the Dot ZIP independently. The candidate can keep the profile private or choose to share it directly with Dot.

## Gather the source files

Locate the latest accepted resume and the candidate’s actual benchmark report in the session attachments or output files. If there is no accepted revision, use the supplied original resume. Preserve its actual format. Use the generated HTML report, including its assets if it has local dependencies. If a required source is missing, empty or unreadable, identify the specific file and request it before reporting completion. Never substitute a blank template, peer resume or an unaccepted draft.

## Export the handoff

Create one downloadable archive named `HireReady-Dot.zip` in a fresh private output location outside any public repository. Preserve previous handoffs. Place the following files at the archive root and preserve relative paths for any report assets.

- A copy of the selected resume and a copy of the report. Keep the source files intact.
- `Application brief.md`. Identify the resume and report by exact filename and record the handoff date. Summarize confirmed target roles, locations, timing, work arrangements and other stated constraints. Record supported experience, accepted edits, and reusable application answers with their source (resume section or candidate confirmation). Preserve individual versus team ownership and measured versus estimated results. For corrections, state the current fact and flag any outdated wording in the report or resume. Keep unanswered questions in a separate section. If the interview was skipped, identify the resume as the available evidence. Include only application-relevant context. Exclude raw chat history, credentials and unrelated memories.
- `Start with Dot.txt`. Copy the starter prompt below verbatim. The receiving agent must be able to use it without the original session or this skill.

Extract the finished ZIP into a fresh folder. Open the extracted brief and starter prompt, resolve the filenames in the brief, verify the resume matches the selected source, and open the report with its local assets. Check the brief against the latest candidate corrections. Return a single download link to the verified ZIP. Tell the candidate to attach it in Dot with this message: “Open the attached ZIP and follow Start with Dot.txt.” If the ZIP cannot be created or delivered, identify the blocker and leave the export incomplete.

## Starter prompt

Read Application brief.md and the resume and benchmark report it identifies. If I also attach a completed application profile, use the legal and preferred names in their corresponding fields. Ask before entering voluntary self-identification answers on an application. Leave unanswered fields unknown. Use my confirmed preferences to find open roles. Memory can suggest search terms or a question to ask me. Verify any new personal claim with me before using it. My latest confirmed correction takes precedence over older resume or report wording. Peer examples and proposed edits are not evidence about me.

Check each opening on the employer’s careers page. Show the employer, title, location, posting link, strongest evidence of fit and any important gap. Check earlier applications if a record is available. Ask me which jobs to prepare.

For each job I select, tailor a separate resume from the supplied base. Preserve the original and its layout. Use only supported facts, highlight the most relevant work, show the substantive changes and check that the exported file opens and reads correctly. Keep each job’s resume clearly identified by employer and role.

Open the employer’s application and autofill supported fields from my confirmed information. Upload and verify the resume for that specific job. Draft written answers from the evidence in the brief. Ask me about missing or ambiguous required answers. Ask whether a new answer applies to this job alone or can be reused. If the site needs my login, verification or manual entry, tell me what I need to complete. If the form cannot be filled, give me the tailored resume and answers.

Only I submit applications manually. Stop before any action that sends an application, including one-click apply, email delivery or a final confirmation. If the next action might send it, hand control to me first. Approval to prepare or review a job never authorizes you to submit it. Show me the employer and role, exact resume filename, answers entered and any fields still needing attention. Leave the application ready for my review and mark it “Awaiting manual submission” when ready. Return control of the filled form to me and remind me to review it and select the final submit button myself.
