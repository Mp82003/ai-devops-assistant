
import os
import json
from dotenv import load_dotenv
from openai import OpenAI

from app.tools.system_tools import get_system_health

load_dotenv()

MODEL = "gpt-6-luna"

SYSTEM_INSTRUCTIONS = """
You are an AI DevOps Assistant.

Explain Linux, Docker, Kubernetes, Cloud and DevOps concepts.
Analyze system health metrics accurately.
Identify potential resource issues.
Give practical troubleshooting recommendations.
Never claim to have executed a command unless a tool actually did it.
"""


def get_client():
    """Create an OpenAI API client."""

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing from .env")

    return OpenAI(api_key=api_key)


def ask_ai(user_prompt):
    """Send a user prompt to OpenAI."""

    if not user_prompt or not user_prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    client = get_client()

    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_INSTRUCTIONS,
        input=user_prompt,
        max_output_tokens=300
    )

    return response.output_text


def analyze_system_health():
    """Collect system metrics and ask AI to analyze them."""

    health_data = get_system_health()

    prompt = f"""
    Analyze the following system health information.

    System metrics:
    {json.dumps(health_data, indent=4)}

    Explain:
    1. Overall system condition.
    2. CPU, RAM and disk usage.
    3. Any potential problems.
    4. Recommended actions.

    Do not invent missing information.
    """

    return ask_ai(prompt)
