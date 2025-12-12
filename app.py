import os
from google import genai

# Create a client using the google-genai SDK
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

print(f"API KEY: ", os.environ.get("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Explain quantum entanglement in one sentence."
)

print(response.text)