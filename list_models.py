import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

print("Listing available models:")
try:
    models = client.models.list()
    for m in models:
        print(m)
except Exception as e:
    print(f"Failed to list models: {e}")
