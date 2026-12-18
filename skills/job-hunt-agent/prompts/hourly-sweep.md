# Hourly early-bird sweep (paste into a recurring job, default "47 * * * *")

Replace the placeholders in angle brackets before scheduling.

```
Hourly early-bird job sweep for <NAME>. Reply in <CHAT LANGUAGE>. Use the job-hunt-agent skill.
Rules, answers and resume: resume-workspace/job-hunt/profile.md and resume-workspace/job-hunt/brief.md. Dashboard Artifact <DASHBOARD URL> (ArtifactData is the source of truth).
Skip this sweep if a full run is still in progress or starts within 10 minutes.
Goal: apply EARLY to roles posted in the last 1 to 2 hours, before they fill up, using one background subagent with a 35 minute limit:
- Boards in resume-workspace/job-hunt/boards.txt via scripts/scan_boards.py with a cutoff 2 hours ago.
- Web search for Greenhouse, Ashby and Lever postings from the last day in the user's eligible locations.
- LinkedIn Easy Apply only if linkedin_easy_apply is true in the profile (scripts/scan_linkedin.py, last 2 hours).
Apply only to new fitting roles that match the profile and are not already in applications.md (match company + role title). Never invent stories or numbers, no new accounts, never send messages or emails.
For each submission: confirmation screenshot uploaded to the Artifact with a favicon logo, an apps doc, and a row in applications.md. Anything that needs the user goes into one actions doc. Close the tabs you opened. Do not update meta/status and do not notify unless someone is waiting for an answer.
If nothing fresh fits, end with one short line saying so. Otherwise end with a very short summary of what was applied.
```
