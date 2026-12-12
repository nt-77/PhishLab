
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "API key not found. Check your .env file."
    )

# Connect to Gemini
client = genai.Client(api_key=api_key)

print("Connecting to Gemini...")

# Send a test request
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain phishing awareness in two simple sentences."
)

# Display the response
print("\nGemini response:")
print(response.text)

print("\nGemini connection successful!")
