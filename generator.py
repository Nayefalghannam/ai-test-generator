import os
import json
from dotenv import load_dotenv
from google import genai
from prompts import build_prompt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"


def generate_test_cases(story):
    response = client.models.generate_content(
        model=MODEL,
        contents=build_prompt(story)
    )
    return json.loads(response.text)


if __name__ == "__main__":
    story = "As a user, I want to log in with my email and password so that I can access my account."
    test_cases = generate_test_cases(story)
    print(f"Generated {len(test_cases)} test cases:\n")
    for tc in test_cases:
        print(tc["id"], "-", tc["title"], f"({tc['technique']})")