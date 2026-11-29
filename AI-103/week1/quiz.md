# Week 1 quiz: Foundry setup, deployments, keyless auth

Answer without notes. Write your answers at the bottom, then open the key.

1. Your Python app runs on Azure App Service and calls a Foundry model. Security says: no secrets in config, and the identity must not be shared with other apps. What do you use?
   A. API key in Key Vault  B. System-assigned managed identity  C. Service principal with a client secret  D. User-assigned managed identity shared by all apps

2. Locally, `lab1_chat.py` fails with HTTP 403. `az account show` works. Most likely cause?
   A. Wrong endpoint  B. Missing data-plane role (e.g. Azure AI User) on the Foundry resource  C. Expired API key  D. Deployment is out of quota

3. A German bank needs prompts and completions processed only inside the EU, but wants more capacity than a single region gives. Which deployment type?
   A. Global Standard  B. Data Zone Standard  C. Global Batch  D. Standard in West US

4. Your deployment returns 429 during a nightly spike. Name **two** fixes, one in code and one in Azure.

5. You must process 2 million product descriptions overnight at the lowest cost. Latency doesn't matter. Which deployment type?

6. A customer-facing chat needs predictable latency at a steady high volume. Which deployment type?

7. True or false: in `openai.responses.create(model=...)`, `model` is the model family name such as `gpt-5-mini`, regardless of what you named the deployment.

8. Security wants to guarantee no one can call the Foundry resource with an API key, even if a key leaks. What setting?

9. Your subscription has 100K TPM of Global Standard quota for a model. One deployment already uses 80K TPM. Can you create a second Global Standard deployment of the same model, in another Foundry resource, with 50K TPM? Why?

10. In multi-turn chat with the Responses API, what are two ways to keep conversation context? What does `store=False` change?

---

My answers:
1.
2.
3.
4.
5.
6.
7.
8.
9.
10.

<details>
<summary>Answer key (open after you answer)</summary>

1. **B.** System-assigned is tied to that one app and has no secret. D is shared, which breaks the rule. A and C still keep a secret around.
2. **B.** You have a token (so not 401), but no role that grants access. Role changes can take a few minutes to apply.
3. **B.** Data Zone Standard keeps processing inside the EU data zone (zones: US, EU, APAC) and pools capacity across its regions. Global could process anywhere.
4. Code: retry with exponential backoff and honor `Retry-After`; reduce `max_output_tokens`; batch/queue requests. Azure: raise the deployment's TPM (if quota allows), request more quota, add a deployment in another region behind a load balancer/APIM, or move to Provisioned.
5. **Global Batch** (asynchronous, about 50% cheaper, 24-hour target turnaround).
6. **Provisioned (PTU)** — reserved throughput gives predictable latency.
7. **False.** It's the deployment name. They're often the same, which is why people get this wrong.
8. Disable local (key) authentication: `disableLocalAuth: true` on the resource (via portal, CLI, Bicep, or Azure Policy). Then only Entra ID works.
9. **No.** Quota belongs to the subscription, not the resource, so a second resource doesn't get fresh quota. 80K + 50K > 100K. Lower the first deployment to 50K, or request more quota. (Since May 2026 Global Standard quota is one pool across all regions, so another region won't help either. Regional Standard is still per region.)
10. (a) `previous_response_id` (server keeps the chain), (b) a **conversation** object (`openai.conversations.create`), or (c) send the full history yourself in `input`. `store=False` means the server doesn't keep the response, so (a) won't work and you must send history yourself.

Scoring: 1 point each; Q4 needs both a code and an Azure fix.
</details>
