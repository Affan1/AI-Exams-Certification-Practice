# Lab 1, step by step (about 1.5-2 hours the first time)

Goal: run `lab1_chat.py` and get an answer from a model in **your** Azure subscription, signed in with
your Microsoft account. No API key anywhere.

Portal menus move around. If a button has a slightly different name, look for the closest match.

---

## Part A: Install tools on your PC (15 min, once per machine)

Open PowerShell and run each line:

```powershell
winget install Microsoft.AzureCLI
```
```powershell
winget install Git.Git
```

Close and reopen PowerShell so the new commands are found. Check:

```powershell
az --version
python --version
```

Python must be 3.11 or newer.

---

## Part B: Create the Foundry project (15 min)

1. Go to **https://ai.azure.com** and sign in with the account that owns your Azure subscription.
2. Choose **Create new** (or **+ New project**).
3. Fill in:
   - **Project name**: `ai103-lab`
   - Open **Advanced options** (if shown):
     - **Subscription**: yours
     - **Resource group**: create new → `rg-ai103`
     - **Region**: `East US 2` or `Sweden Central` (they have most models)
     - **Foundry resource name**: something unique, e.g. `ai103-affan-foundry`
4. Click **Create** and wait 2-5 minutes.
5. When the project home page opens, find **Project endpoint** and click copy. It looks like:
   `https://ai103-affan-foundry.services.ai.azure.com/api/projects/ai103-lab`
   Paste it into Notepad for now.

> Exam point: the **Foundry resource** (type `Microsoft.CognitiveServices/accounts`, kind `AIServices`)
> is the parent. The **project** is a child inside it. Deployments live on the resource.

---

## Part C: Deploy a model (10 min)

1. In your project, open **Models** (sometimes under **Build** or **Discover → Model catalog**).
2. Search for **gpt-5-mini** and select it (if unavailable, pick any small chat model like `gpt-4.1-mini`).
3. Click **Deploy**. Choose **Custom settings** (not default) so you see every option.
4. Fill in:
   - **Deployment name**: `gpt-5-mini` (this exact name goes in your code)
   - **Deployment type**: `Global Standard`
   - **Tokens per minute (TPM) limit**: set it low, e.g. **10K**. You'll hit this on purpose later.
5. Click **Deploy**.
6. Test it in the **Playground** (button on the deployment page): type "hello". If it answers, the model works.

Before you leave the deploy screen, read the other deployment types in the dropdown. The quiz asks about them.

---

## Part D: Check your role (5 min)

You need the **Foundry User** role on the Foundry resource (old name: *Azure AI User*).
If you own the subscription and made the project in the portal, it was **added automatically**. Check it:

1. Go to **https://portal.azure.com** → search your Foundry resource name (e.g. `ai103-affan-foundry`).
2. Left menu → **Access control (IAM)** → **Check access** → **View my access**.
3. You should see **Foundry User** (or Azure AI User). If not: **+ Add** → **Add role assignment** →
   search `Foundry User` → **Members**: select yourself → **Review + assign**.

---

## Part E: Set budget alert (5 min)

1. portal.azure.com → search **Cost Management** → **Budgets** → **+ Add**.
2. Scope: resource group `rg-ai103`. Amount: **$20**. Alerts at 50% and 90% to your email.

---

## Part F: Run the code (15 min)

```powershell
git clone https://github.com/Affan1/AI-Exams-Certification-Practice.git
```
```powershell
cd AI-Exams-Certification-Practice\AI-103
```
```powershell
python -m venv .venv
```
```powershell
.\.venv\Scripts\Activate.ps1
```
(If PowerShell blocks scripts: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then try again.)
```powershell
pip install -r requirements.txt
```
```powershell
copy .env.example .env
```
```powershell
notepad .env
```

In Notepad, paste your values and save:

```
FOUNDRY_PROJECT_ENDPOINT=https://ai103-affan-foundry.services.ai.azure.com/api/projects/ai103-lab
FOUNDRY_MODEL_DEPLOYMENT=gpt-5-mini
```

Sign in (a browser window opens; pick your subscription if asked):

```powershell
az login
```

Run it:

```powershell
python week1/lab1_chat.py "What is a deployment in Foundry?"
```

**Success looks like:** a short answer, then a line with `response id`, `model` and `tokens`.

---

## Part G: Break it on purpose (20 min), the part that teaches the exam

Do one at a time, write the error you see in the table in `README.md`, then fix it.

| Break it by | Expect |
| --- | --- |
| Set `FOUNDRY_MODEL_DEPLOYMENT=wrong-name` in `.env` | **404** (deployment not found) |
| Change the project name at the end of the endpoint | **404** or an endpoint error |
| `az logout`, then run | `CredentialUnavailableError` / `ClientAuthenticationError` (no credential found) |
| Remove your Foundry User role in IAM, wait ~5 min, run | **403** (signed in, but not allowed) |

Put everything back and run once more to confirm it works.

---

## Common problems

| Problem | Fix |
| --- | --- |
| `KeyError: 'FOUNDRY_PROJECT_ENDPOINT'` | `.env` isn't in the `AI-103` folder, or you ran from another folder. `cd` into `AI-103` and run again |
| `DefaultAzureCredential failed to retrieve a token` | Run `az login`. On the office laptop: `az login --tenant <your tenant id>` |
| 403 right after setup | Role changes take up to ~5-10 min. Wait and retry |
| `az` not found | Reopen PowerShell after installing |
| `Activate.ps1 cannot be loaded` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| Model not in the list | Pick another region's resource or a different small model |

When it works, do Lab 1b (`lab1b_multiturn.py`), then `quiz.md`.
