import os 
import json
from dotenv import load_dotenv
from google import genai
from prompts import build_prompt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY not found. Check your .env file.")
    exit()

client = genai.Client(api_key=api_key)

story = "As a user , I want to log in with my email and password so that I can access my account."

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=build_prompt(story)
)

try:
    test_cases = json.loads(response.text)
except json.JSONDecodeError:
    print("Error: the AI did not return valid JSON.")
    print(response.text)
    exit()

print(f"Generated {len(test_cases)} test cases:\n")
for tc in test_cases:
    print(tc["id"], "-", tc["title"], f"({tc['technique']})")