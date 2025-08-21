import os, json
from typing import Dict
from openai import OpenAI
from dotenv import load_dotenv
from src.core.json_schema import TEST_CASES_JSON_SCHEMA

# Load .env variables
load_dotenv()

def generate_with_openai(feature: str, stories_text: str, instructions: str, model: str = "gpt-4o-mini") -> Dict:
    """
    Generate structured test cases using OpenAI Chat Completions.
    We explicitly instruct the model to return JSON only.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not found in .env file")

    client = OpenAI(api_key=api_key)

    user_prompt = (
        f"{instructions}\n\n"
        f"Feature: {feature}\n\n"
        f"Requirements:\n{stories_text}\n\n"
        f"Schema (follow exactly):\n{json.dumps(TEST_CASES_JSON_SCHEMA, indent=2)}\n\n"
        f"Respond with JSON only, no explanations."
    )

    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a senior QA engineer generating test cases."},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2,
        max_tokens=1500
    )

    text = resp.choices[0].message.content
    return json.loads(text)
