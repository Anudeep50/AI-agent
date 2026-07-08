import json
import re

from gemini_service import ask_gemini


class JobAgent:

    def decide(self, page, profile):

        prompt = f"""
You are an AI Job Application Assistant.

User Profile:
{json.dumps(profile, indent=2)}

Visible Input Fields:
{json.dumps(page["inputs"], indent=2)}

Your task:
1. Match the user's profile with the visible input fields.
2. Return ONLY a JSON array.
3. Never explain anything.
4. Never use markdown.
5. Use the input index.

Example:

[
    {{
        "action": "fill",
        "index": 0,
        "value": "john@gmail.com"
    }},
    {{
        "action": "fill",
        "index": 1,
        "value": "John"
    }}
]
"""

        response = ask_gemini(prompt)

        print("\n===== GEMINI =====")
        print(response)
        print("==================\n")

        response = re.sub(r"```json", "", response)
        response = re.sub(r"```", "", response)

        return json.loads(response.strip())