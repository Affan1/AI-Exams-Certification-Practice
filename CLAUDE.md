# Context for Claude sessions (works on any machine)

This repo is my AI certification practice. I clone it on my home PC and on my office laptop,
so **everything a coaching session needs lives here** or in the tracker. Do not rely on local memory.

## Who I am
- .NET developer (C#, ASP.NET Core, Azure), 4+ years. MSc in AI. Based in Karachi (Asia/Karachi time).
- Comfortable with Azure and ML theory; Python and the Foundry SDK are the newer part.

## Current goal: Microsoft AI-103 (Azure AI Apps and Agents Developer Associate)
- Python + Microsoft Foundry. Pass mark 700/1000.
- Weights: Plan/manage 25-30%, GenAI & agents 30-35%, Vision / Text / Info extraction 10-15% each.
- Study guide: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103
- Practice assessment: https://aka.ms/AI103-PA (target 80%+ before booking, mid-to-late Jan 2027).

## Tracker (source of truth for progress)
- Claude Sheet "AI-103 Study Tracker": https://claude.ai/artifact/2Xig9bNjiyVfWQveU9e8QR
  - Sheet `Plan`: one row per week (rows 6-11), columns Hours done (F), Done checkbox (G), Notes (H).
  - Sheet `Exam domains`: Confidence (1-5) in column D.
- When I finish something, update the tracker (hours, Done, notes, confidence) and the
  progress log in `AI-103/README.md`, then commit and push so the other machine sees it.

## 6-week plan (starts Mon 30 Nov 2026)
| Week | Starts | Focus | Folder |
| --- | --- | --- | --- |
| 1 | 2026-11-30 | Foundry setup + keyless model calls (DefaultAzureCredential, Responses API) | `AI-103/week1` |
| 2 | 2026-12-07 | RAG with Azure AI Search + Content Understanding on invoices | `AI-103/week2` |
| 3 | 2026-12-14 | Agents: tools, memory, human approval | `AI-103/week3` |
| 4 | 2026-12-21 | Multi-agent, evaluation, tracing, responsible AI | `AI-103/week4` |
| 5 | 2026-12-28 | Security/ops + speech/translation/vision (incl. image/video generation) | `AI-103/week5` |
| 6 | 2027-01-04 | Practice assessment to 80%+, book exam | `AI-103/week6` |

## How to coach me
- Be direct. Hands-on Python labs first, theory second.
- Each week folder has: `README.md` (lab steps + exam notes), lab scripts, `quiz.md`.
- Quiz me with scenario-style questions like the real exam; record my score in the week README.
- Check current Microsoft Learn docs before writing SDK code; the Foundry SDK changes fast.
- Never commit `.env` or keys. Labs use keyless auth (Entra ID) only.
