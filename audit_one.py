import os
import sys
from google import genai
from google.genai import types

GEMINI_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=GEMINI_KEY)

task_name = "absoluteValuesSumMinimization"
task_id = "absolute_values_sum_minimization"
with open(f"codesignal_problems/task_{task_id}.txt", "r") as f:
    description = f.read()

print(f"[*] Attempting to audit task: {task_name}")

prompt = f"""
You are an enterprise quality-assurance backend agent auditing our CodeSignal company task repository.
Review the following programming task description and provide a highly optimized, clean Python 3 solution.
Do not use complex dependencies or external libraries. Include concise docstrings explaining time and space complexity.

Task Name: {task_name}
Description:
{description}
"""

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
        )
    )
    print("[+] Audit successful!")
    print("Response text length:", len(response.text))
    # print(response.text[:200] + "...")
except Exception as e:
    print(f"[!] Audit failed: {e}")
    if hasattr(e, "status_code"):
        print(f"Status Code: {e.status_code}")
