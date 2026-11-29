"""Week 1 / Lab 1b: multi-turn chat, streaming, and error handling.

Run:  python week1/lab1b_multiturn.py      (type 'exit' to quit)

What to notice:
- previous_response_id chains turns on the server, so you don't resend history.
- store=False would turn that off; you'd then send the whole history yourself.
- A 429 means you hit the deployment's TPM/RPM limit. The SDK retries with backoff;
  this script shows where you'd handle it yourself.
"""

import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import APIStatusError, RateLimitError

load_dotenv()

project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
deployment = os.environ["FOUNDRY_MODEL_DEPLOYMENT"]

previous_id = None
total_tokens = 0

while True:
    user = input("\nyou> ").strip()
    if user.lower() in {"exit", "quit", ""}:
        break
    try:
        stream = openai.responses.create(
            model=deployment,
            instructions="You are a concise Azure tutor.",
            input=user,
            previous_response_id=previous_id,
            stream=True,
        )
        print("ai > ", end="", flush=True)
        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
            elif event.type == "response.completed":
                previous_id = event.response.id
                total_tokens += event.response.usage.total_tokens
        print(f"\n   [running total: {total_tokens} tokens]")
    except RateLimitError as e:
        print(f"\n429 rate limited. Retry-After: {e.response.headers.get('retry-after')}s")
    except APIStatusError as e:
        # 401 = no/invalid token, 403 = token OK but missing RBAC role, 404 = wrong deployment name
        print(f"\nHTTP {e.status_code}: {e.message}")
