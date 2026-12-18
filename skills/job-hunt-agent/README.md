# Job hunt agent

A Claude Code skill that runs your remote job search for you: it reads your resume and targets, applies to fitting roles with your real data, keeps evidence of every submission, follows up on replies, and shows everything in a private CRM dashboard. You only handle what a person has to do: videos, tests, interviews.

> **Resumen en español:** una skill de Claude Code que busca y aplica a vacantes remotas por ti con tu CV y tus roles, guarda captura de cada postulación, revisa tu correo y te muestra todo en un dashboard (CRM) privado. Tú solo haces lo que requiere una persona: videos, pruebas y entrevistas. Los pasos de instalación están abajo.

## What it does

| Piece | What you get |
| --- | --- |
| **Setup** | Claude reads your resume, asks your targets once (roles, countries, pay floor, stacks to avoid) and writes `profile.md`. |
| **CRM dashboard** | A private claude.ai Artifact with: to-do list ("Te toca"), requests to the agent, applications table with screenshot evidence, recruiters, metrics (response and interview rates), and a Videos section with scripts and a teleprompter. |
| **Full run** (3 times a day) | Reads your requests, checks email and LinkedIn messages for replies, applies to 10+ new roles, updates the dashboard. |
| **Hourly sweep** | Checks only postings from the last 2 hours, so you apply before they fill up. |
| **Your queue** | Anything that needs you (video, test, CAPTCHA, a personal story, account sign-up) lands in the dashboard with the exact question and a suggested answer built only from your resume. |

## Requirements

- [Claude Code](https://claude.com/claude-code) with a claude.ai account that can publish Artifacts.
- [Claude in Chrome](https://claude.com/chrome) connected to the Chrome where you are signed in to the job sites.
- Optional: the Gmail connector (to read replies) and a calendar for interview slots.
- Python 3 for the scan scripts.
- Your computer on while runs are scheduled. Scheduled jobs in Claude Code expire after 7 days; ask Claude to renew them.

## Install

```bash
git clone https://github.com/espinosacodes/dreamJob.git
cd dreamJob
mkdir -p .claude/skills && ln -s ../../skills/job-hunt-agent .claude/skills/job-hunt-agent
claude
```

Then tell Claude: **"set up my job hunt with resume ~/path/to/resume.pdf"**. It walks you through the profile, publishes your dashboard, and offers to schedule the runs.

Everything personal is written to `resume-workspace/job-hunt/`, which is gitignored: profile, resume text, application log, screenshots.

## How the pieces fit

```
skills/job-hunt-agent/
  SKILL.md                    the procedure Claude follows (setup, full run, sweep)
  templates/profile.example.md your facts, targets and standard answers
  templates/agent-brief.md     rules every application subagent follows
  templates/dashboard.html     the CRM Artifact (db + assets capabilities)
  templates/boards.example.txt Greenhouse / Ashby / Lever boards to scan
  prompts/full-run.md          scheduled prompt, 3 times a day
  prompts/hourly-sweep.md      scheduled prompt, every hour
  scripts/scan_boards.py       recent postings from public ATS APIs
  scripts/scan_linkedin.py     recent LinkedIn cards (opt-in, see warning)
  scripts/build_app_docs.py    results file to dashboard docs and log rows
```

## Rules the agent follows

- It never invents experience, numbers or stories. Anything not in your resume or profile goes to your queue.
- It never creates accounts, types passwords, solves CAPTCHAs or enters verification codes.
- It never sends emails or messages for you unless you ask for that specific message.
- EEO questions default to "prefer not to say".
- It stops when Claude Code's permission system blocks an action instead of working around it.
- Every submission has a confirmation screenshot in the dashboard.

## LinkedIn warning

LinkedIn's terms forbid automated applying, and accounts that apply in bulk can be restricted. Easy Apply is therefore **off by default** (`linkedin_easy_apply: false` in your profile). The default sources are company boards on Greenhouse, Ashby and Lever, which publish public APIs. Turn LinkedIn on only if you accept that risk for your own account, and keep the volume modest.

## Tips from real use

- Big foreign companies often list their own remote roles for your country on their careers page (found via searches like "Integration Engineer" or "Solutions Engineer"). Add their boards to `boards.txt`.
- The hourly sweep finds little at night in Latin American time zones; the morning runs find the most.
- Many good roles ask for a short intro video. Record one 2-minute general video (Loom works) and approve reusing it; the dashboard's Videos section has scripts and a teleprompter.
- Answer the dashboard's questions in batches. Every fact you confirm is saved to your profile and reused, so later runs need you less.
- The dashboard UI text is in Spanish; ask Claude to translate `templates/dashboard.html` before publishing if you prefer another language.
