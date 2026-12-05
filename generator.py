import os
import json
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from prompts import build_prompt, build_review_prompt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"


class TestCase(BaseModel):
    id: str
    title: str
    technique: str
    steps: list[str]
    expected_result: str

class Issue(BaseModel):
    type: str
    quote: str
    problem: str
    question: str


def ask_ai(prompt, schema):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": schema
        }
    )
    return json.loads(response.text)


def generate_test_cases(story):
    return ask_ai(build_prompt(story), list[TestCase])


def review_story(story):
    return ask_ai(build_review_prompt(story), list[Issue])


if __name__ == "__main__":
    story = "As a user, I want the search page to be fast and easy to use."
    issues = review_story(story)
    print(f"Found {len(issues)} issues:\n")
    for issue in issues:
        print(f"[{issue['type']}] \"{issue['quote']}\"")
        print("  Problem:", issue["problem"])
        print("  Ask:", issue["question"])
        print()
    