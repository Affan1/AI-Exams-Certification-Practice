# Week 1: Foundry setup + keyless model calls (30 Nov - 6 Dec 2026, ~8 h)

> **Start here: [LAB1-STEPS.md](LAB1-STEPS.md)** has every click and command for Days 1-3.

Exam areas: *Plan and manage* (choose models, deployment options, quotas, keyless credentials,
role policies) and *GenAI* ("Configure an application to connect to a Foundry project").

## Done when
- [ ] Foundry resource + project created, $20 budget alert on the resource group
- [ ] `gpt-5-mini` (or similar) deployed; you can say which **deployment type** you picked and why
- [ ] `lab1_chat.py` prints an answer and token usage, with **no API key** anywhere
- [ ] You caused and read a **403** (remove your role, run, add it back)
- [ ] `lab1b_multiturn.py` keeps context across turns
- [ ] Quiz: 8/10 or better (`quiz.md`)

## Day by day

**Day 1 (1.5 h) Portal setup**
1. Create a resource group `rg-ai103` in a region that has the model you want (East US 2 or Sweden Central are safe bets).
2. [ai.azure.com](https://ai.azure.com) → create a Foundry project. Note the **project endpoint**.
3. Cost Management → Budgets → $20 on `rg-ai103`, alert at 50% and 90%.
4. Look at the resource in the Azure portal: it's a `Microsoft.CognitiveServices/accounts` with kind `AIServices`. The project is a child resource. Exam asks about this hierarchy.

**Day 2 (1.5 h) Deploy a model**
1. Foundry → Models → deploy `gpt-5-mini`. Read every option on the deploy screen:
   deployment type (Global Standard / Data Zone Standard / Standard / Provisioned / Global Batch), TPM limit, content filter, version upgrade policy.
2. Set the TPM limit low (e.g. 10K) on purpose. You'll hit it in Lab 1b.
3. Open Management → Quota. Find where the subscription's TPM quota for that model + region is shown.

**Day 3 (2 h) Keyless call (`lab1_chat.py`)**
1. Check you have **Foundry User** (renamed from *Azure AI User*) on the Foundry resource. It's auto-assigned if you own the subscription.
2. Set up the Python env (see `../README.md`), fill `.env`, `az login`.
3. `python week1/lab1_chat.py "What is a deployment in Foundry?"`
4. Break it on purpose, one thing at a time, and note the error:
   - wrong deployment name → 404
   - remove your role assignment (wait ~5 min) → 403
   - `az logout` → `CredentialUnavailableError` from the credential chain

**Day 4 (1.5 h) Multi-turn + limits (`lab1b_multiturn.py`)**
1. Chat 3-4 turns; confirm it remembers earlier turns (via `previous_response_id`).
2. Paste a huge prompt a few times quickly to hit the 10K TPM limit → 429. Read the `retry-after` header.
3. Optional: change `instructions`, add `temperature=0.2` or `max_output_tokens=100`, compare outputs. (Reasoning models may reject some sampling params; read the error.)

**Day 5 (1.5 h) Theory + quiz**
- Read: [Foundry SDK overview](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview?pivots=programming-language-python), [deployment types](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types), [quotas and limits](https://learn.microsoft.com/azure/foundry/foundry-models/quotas-limits), [manage quota](https://learn.microsoft.com/azure/foundry/how-to/quota), [RBAC for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry).
- Do `quiz.md` without notes. Record your score below.

## Exam notes (memorize)
- **Keyless** = Entra ID tokens. Locally `DefaultAzureCredential` uses your `az login`; in Azure it uses the **managed identity**. Production code often uses `ManagedIdentityCredential` directly so it can't fall back to something unexpected.
- To **ban keys** entirely: set `disableLocalAuth: true` on the resource.
- **401** = no or bad token. **403** = token fine, role missing. **404** = wrong deployment name or endpoint. **429** = over TPM/RPM; back off and honor `Retry-After`.
- **Quota** is TPM per subscription, per model (and per deployment type). You split it across deployments. RPM is derived from TPM. Since May 2026 Foundry is moving to **subscription-level pools**: Global Standard shares one pool across all regions; Data Zone Standard shares one pool per zone. Regional Standard is still per region. Quota is not a cost control: use budgets.
- **Data residency**: Global = could process anywhere. Data Zone = within the zone (US, EU or APAC). Standard (regional) = that region only. **Provisioned (PTU)** = reserved throughput, predictable latency. **Batch** = 24 h turnaround, about half the price.
- In code, `model=` takes the **deployment name**.

## My results
| Date | Lab | Notes |
| --- | --- | --- |
| | | |

Quiz score: __ / 10
