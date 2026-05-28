
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

from app.schemas.ir_schema import IRSchema

# Load environment variables
load_dotenv()

# OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def extract_intent(user_prompt: str):

    prompt = f"""
You are an AI software architect.

Return STRICT JSON only.

Required JSON structure:

{{
  "app_name": "string",
  "entities": [
    {{
      "name": "string",
      "fields": ["field1", "field2"]
    }}
  ],
  "roles": ["role1", "role2"],
  "features": ["feature1", "feature2"]
}}

Rules:
- No markdown
- No explanations
- No extra nesting
- No 'app' wrapper
- Always include all fields

User Request:
{user_prompt}
"""

    # Fallback models
    MODELS = [
        "openai/gpt-oss-20b:free",
        "meta-llama/llama-3.3-70b-instruct:free",
        "mistralai/mistral-7b-instruct:free"
    ]

    response = None

    for model_name in MODELS:

        try:

            print(f"\nTrying model: {model_name}")

            response = client.chat.completions.create(
                model=model_name,
                temperature=0,
                extra_headers={
                    "HTTP-Referer": "http://localhost:3000",
                    "X-Title": "CompileAI"
                },
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            print(f"Success with model: {model_name}")

            break

        except Exception as e:

            print(f"Model failed: {model_name}")
            print(e)

    if response is None:
        raise Exception("All models failed")

    # Extract response
    content = response.choices[0].message.content

    if content is None:
        raise ValueError("Empty response")

    # Convert to string
    content = str(content)

    # Remove markdown formatting
    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    print("\nRAW OUTPUT:\n")
    print(content)

    # Parse JSON
    data = json.loads(content)

    # Repair Layer
    if "app" in data:

        app_data = data["app"]

        repaired_data = {
            "app_name": app_data.get("name", "Generated App"),
            "entities": app_data.get("entities", []),
            "roles": app_data.get("roles", []),
            "features": app_data.get("features", [])
        }

        data = repaired_data

    # Validate with schema
    validated = IRSchema(**data)

    return validated
