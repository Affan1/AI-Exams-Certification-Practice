# AI-103 practice (Azure AI Apps and Agents Developer Associate)

Tracker: [AI-103 Study Tracker](https://claude.ai/artifact/2Xig9bNjiyVfWQveU9e8QR) ·
Study guide: [AI-103 skills measured](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103) ·
Practice assessment: https://aka.ms/AI103-PA

## Set up on a new machine (home PC or office laptop)

```powershell
git clone https://github.com/Affan1/AI-Exams-Certification-Practice.git
cd AI-Exams-Certification-Practice\AI-103
python -m venv .venv     # Python 3.11+ (home PC has 3.14)
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # then fill in your project endpoint + deployment name
az login                 # keyless auth: DefaultAzureCredential picks this up
```

Office laptop notes:
- If the corporate proxy blocks `pip`, try `pip install --proxy http://<proxy>:<port> -r requirements.txt`.
- If your work account is in a different Entra tenant, run `az login --tenant <your-personal-tenant-id>`.
- `.env` is git-ignored: create it on each machine. Never commit keys.

## Start or end a session

```powershell
git pull        # start: get what you did on the other machine
git add -A; git commit -m "W1: <what you did>"; git push   # end
```

## Weeks

| Week | Folder | Status |
| --- | --- | --- |
| 1. Foundry setup + keyless calls | [week1](week1/README.md) | Not started |
| 2. RAG + Content Understanding | week2 | Not started |
| 3. Agents: tools, memory, approvals | week3 | Not started |
| 4. Multi-agent, evaluation, tracing, RAI | week4 | Not started |
| 5. Security/ops + speech/translation/vision | week5 | Not started |
| 6. Practice assessment + booking | week6 | Not started |

## Progress log

| Date | Machine | What I did | Hours | Quiz score |
| --- | --- | --- | --- | --- |
| | | | | |
