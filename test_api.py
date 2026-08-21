import os
from google import genai

try:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("GEMINI_API_KEY is not set.")
    else:
        print(f"API Key present (length {len(api_key)})")
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Hello! Reply with test."
        )
        print("Response received successfully:")
        print(response.text)
except Exception as e:
    print("API call failed with exception:")
    print(type(e))
    print(e)
