import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY not found. Check your .env file.")
    exit()

client = genai.Client(api_key=api_key)

story = "As a user , I want to log in with my email and password so that I can access my account."

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Write test cases for this user story: " + story
)

print(response.text)