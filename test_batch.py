import os
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from typing import List

class CodeSignalTask(BaseModel):
    id: str
    name: str
    description: str

class TaskBatch(BaseModel):
    tasks: List[CodeSignalTask]

GEMINI_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=GEMINI_KEY)

category = "Basic Math & Number Properties"
prompt = f"Generate 2 'EASY' programming challenges for: '{category}'."

print(f"[*] Requesting test batch...")
try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TaskBatch,
            temperature=0.4,
        )
    )
    print("[+] Batch generation successful!")
    print(response.text)
except Exception as e:
    print(f"[!] Batch generation failed: {e}")
