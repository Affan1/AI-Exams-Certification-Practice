"""Week 1 / Lab 1: keyless call to a Foundry model with the Responses API.

Run:  python week1/lab1_chat.py "Explain TPM quota in one sentence"
Needs: az login, the 'Foundry User' role (formerly 'Azure AI User') on the Foundry project, and a .env file (see .env.example).
"""

import os
import sys

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
deployment = os.environ["FOUNDRY_MODEL_DEPLOYMENT"]
prompt = " ".join(sys.argv[1:]) or "In two sentences, what is Microsoft Foundry?"

# No API key anywhere: DefaultAzureCredential tries env vars, managed identity,
# Azure CLI, etc., and gets an Entra ID token for the project.
project = AIProjectClient(endpoint=endpoint, credential=DefaultAzureCredential())
openai = project.get_openai_client()

response = openai.responses.create(
    model=deployment,  # the DEPLOYMENT name, not the model family name
    instructions="You are a concise Azure tutor. Answer in plain English.",
    input=prompt,
)

print(response.output_text)
print("-" * 60)
print(f"response id : {response.id}")
print(f"model       : {response.model}")
u = response.usage
print(f"tokens      : input={u.input_tokens} output={u.output_tokens} total={u.total_tokens}")
