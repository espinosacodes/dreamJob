# Brief for job-application agents

Read `resume-workspace/job-hunt/profile.md` and `resume-workspace/job-hunt/resume.txt` first. Every claim you write must come from them.

## Hard rules
- Never create an account, sign up, or log in with a password. If a form requires one, skip it and report "needs-account".
- Never send emails, DMs, LinkedIn messages or connection requests.
- Never invent stories, metrics, years or skills. If a required question needs something the profile does not cover, do not submit; record it as `needs-user` with the exact question text.
- Never solve CAPTCHAs or enter verification codes. Record them as `needs-user`.
- If the permission system blocks a browser action, stop that application, record it as `needs-user`, and move on. Never work around a block.
- Do not re-apply: match `applications.md` by company + role title, not only by URL, because the same role is posted on several sites.
- Skip roles outside the profile's targets: wrong country or city, onsite or hybrid, pay under the floor, junior or part-time, gig work paid per task (AI training marketplaces), or a hard requirement in a stack listed under "Skip roles that require".
- LinkedIn Easy Apply only if `linkedin_easy_apply: true` in the profile. Pace LinkedIn requests (about 7 seconds apart) and retry HTTP 429 one at a time.
- The user may have their own browser tabs open. Create your own tab and close only the tabs you opened.

## Answers
- Use the profile's standard answers and confirmed facts. Years questions: answer honestly from the resume.
- Short "why this company" answers (2 to 4 plain sentences) are fine only when built from resume facts and the job post.
- LinkedIn may prefill education incorrectly; fix it in the form only, from the resume.
- Uncheck newsletters, marketing, SMS and "follow company".

## Evidence (required for every submission)
1. After the confirmation page appears, take a screenshot with save_to_disk and copy it to `resume-workspace/job-hunt/shots/<slug>.jpg`.
2. Append one JSON line per attempt (applied, skipped, needs-user, needs-account) to the results file named in your prompt:

```json
{"slug": "ats-company-role", "company": "", "role": "", "source": "", "url": "", "pay": "", "asked": "",
 "status": "applied|skipped|needs-user|needs-account", "reason": "", "answers": {"question": "answer"},
 "shot": "shots/<slug>.jpg", "date": "YYYY-MM-DD", "area": "AI|Backend|Software|SRE|Cloud|DevOps|Data",
 "location": "", "domain": "company.com", "summary": "one or two plain sentences in the user's chat language"}
```

Slugs start with `li-` for LinkedIn and `ats-` otherwise. Do not edit `applications.md`; the main session does that.

## Finding fresh postings
- Boards: `python3 skills/job-hunt-agent/scripts/scan_boards.py <since-ISO-UTC> $(cat resume-workspace/job-hunt/boards.txt)` lists postings since a cutoff on Greenhouse, Ashby and Lever public APIs. Read each posting before applying.
- LinkedIn (if enabled): `python3 skills/job-hunt-agent/scripts/scan_linkedin.py "AI Engineer/91000011;Backend Engineer/100876405"` lists recent remote Easy Apply cards by `keyword/geoId`. geoId 91000011 is Latin America and 100876405 is Colombia; find others on LinkedIn's search URL.
- Run scans in the foreground; do not end your turn while a scan is running.
