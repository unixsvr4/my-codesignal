import os
import sys
import json
import time
import random
from typing import List
from pydantic import BaseModel, Field

# Ensure we can import the installed packages
from google import genai
from google.genai import types

# 1. Configuration Check
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    print("Error: Please set the GEMINI_API_KEY environment variable.")
    sys.exit(1)

# Initialize the official Google Gen AI Client
ai_client = genai.Client(api_key=GEMINI_KEY)

# Directory configurations
PROBLEMS_DIR = "codesignal_problems"
AUDIT_DIR = "codesignal_audit"
os.makedirs(PROBLEMS_DIR, exist_ok=True)
os.makedirs(AUDIT_DIR, exist_ok=True)

# Define schemas for structured outputs
class CodeSignalTask(BaseModel):
    id: str = Field(description="A unique lowercase alphanumeric ID for the task, e.g., 'cs_01', 'cs_02', or matching actual CodeSignal standard naming like 'check_palindrome'.")
    name: str = Field(description="The clean name of the CodeSignal problem, e.g., 'centuryFromYear', 'checkPalindrome', 'adjacentElementsProduct'.")
    description: str = Field(description="The complete problem description, inputs/outputs structure, constraints, and detailed examples.")

class TaskBatch(BaseModel):
    tasks: List[CodeSignalTask]

# 10 categories to guide Gemini to generate diverse and distinct problems
CATEGORIES = [
    "Basic Math & Number Properties (e.g., centuryFromYear, isLucky, digitDegree)",
    "String Manipulation (e.g., checkPalindrome, reverseInParentheses, variableName)",
    "Array & List Basics (e.g., adjacentElementsProduct, arrayReplace, evenDigitsOnly)",
    "Matrix & 2D Arrays (e.g., boxBlur, minesweeper, chessBoardCellColor)",
    "Set & Dictionary/Map (e.g., commonCharacterCount, differentSymbolsNaive, areSimilar)",
    "Simple Searching, Sorting & Math Minimization (e.g., absoluteValuesSumMinimization, extractEachKth)",
    "Coordinate Geometry & Game/Movement Rules (e.g., bishopAndPawn, circleOfNumbers)",
    "Arithmetic Progression, Financials, & Greedy Choice (e.g., depositProfit, growingPlant, knapsackLight)",
    "Boundaries, Patterns, & Iterations (e.g., addBorder, avoidObstacles, arrayChange)",
    "Validation, Formatting & Real-world Edge Cases (e.g., isIPv4Address, isBeautifulString, findEmailDomain)"
]

def call_gemini_with_retry(api_call_func, *args, max_retries=6, **kwargs):
    """Wraps Gemini API calls with exponential backoff for robust operation against rate limits (429)."""
    backoff = 5.0
    for attempt in range(max_retries):
        try:
            return api_call_func(*args, **kwargs)
        except Exception as e:
            err_msg = str(e)
            print(f"[!] API call failed (attempt {attempt + 1}/{max_retries}): {err_msg}")
            if "429" in err_msg or "ResourceExhausted" in err_msg or "Quota" in err_msg or "limit" in err_msg.lower():
                sleep_time = backoff + random.uniform(0.5, 1.5)
                print(f"[*] Rate limit/Quota hit. Sleeping for {sleep_time:.2f} seconds before retrying...")
                time.sleep(sleep_time)
                backoff *= 2.0
            else:
                # Other transient network errors
                time.sleep(3)
    raise Exception("Max retries exceeded. Gemini API request failed repeatedly.")

def generate_batch(category: str, batch_num: int, existing_names: List[str]) -> List[CodeSignalTask]:
    """Generates a batch of 10 unique, high-quality CodeSignal problems for the given category."""
    exclude_list = ", ".join(existing_names) if existing_names else "None"
    prompt = f"""
    You are an expert curriculum designer and QA engineer for CodeSignal.
    Generate exactly 10 'EASY' level programming challenges that belong to the category: '{category}'.
    
    CRITICAL:
    - These must be high-quality and directly modeled after actual classic CodeSignal Arcade/Intro or Company Challenge easy problems.
    - Avoid duplicates with any previously generated tasks: [{exclude_list}].
    - For each task, provide:
      1. A unique, short lowercase snake_case or simple ID (e.g., 'cs_math_01', 'is_lucky').
      2. The official name of the problem (e.g., 'checkPalindrome', 'isLucky').
      3. A complete, detailed description including input/output format, constraints, and at least two examples with explanations.
    """
    
    print(f"[*] Requesting Batch {batch_num}/10 for category: {category}")
    
    response = call_gemini_with_retry(
        ai_client.models.generate_content,
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TaskBatch,
            temperature=0.4,
        )
    )
    
    try:
        data = json.loads(response.text)
        # Handle cases where response might be wrapped or under key
        if "tasks" in data:
            return [CodeSignalTask(**t) for t in data["tasks"]]
        elif isinstance(data, list):
            return [CodeSignalTask(**t) for t in data]
        else:
            raise ValueError(f"Unexpected JSON structure: {response.text[:200]}")
    except Exception as e:
        print(f"[!] Error parsing batch JSON: {e}")
        # Fallback raw parse or raise
        raise e

def audit_and_solve_task(task: CodeSignalTask, idx: int, total: int):
    """Audits and generates a fully optimized Python 3 solution for the task."""
    print(f"[*] Auditing Task [{idx}/{total}]: '{task.name}' (ID: {task.id})...")
    
    prompt = f"""
    You are an enterprise quality-assurance backend agent auditing our CodeSignal company task repository.
    Review the following programming task description and provide a highly optimized, clean Python 3 solution.
    Do not use complex dependencies or external libraries. Include concise docstrings explaining time and space complexity.
    
    Task Name: {task.name}
    Description:
    {task.description}
    """
    
    response = call_gemini_with_retry(
        ai_client.models.generate_content,
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2, # Deterministic code generation
        )
    )
    
    # Save the output locally into the audit directory
    filename = f"{AUDIT_DIR}/task_{task.id}.py"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f'"""\nSolution for: {task.name}\nTask ID: {task.id}\n"""\n\n')
        f.write(response.text)
    
    print(f"[+] Saved vetted Python solution to {filename}")

def main():
    print("=" * 60)
    print("Starting CodeSignal Audit & Problem Extraction Pipeline via Google Gen AI SDK")
    print("=" * 60)
    
    all_tasks = []
    existing_names = []
    
    # Phase 1: Retrieve / Compile 100 unique problems
    print("\n[Phase 1] Compiling 100 easy CodeSignal problems...")
    for i, category in enumerate(CATEGORIES, 1):
        try:
            # We fetch 10 problems per category to reach exactly 100
            tasks = generate_batch(category, i, existing_names)
            
            # Save the raw task descriptions and add them to our lists
            for t in tasks:
                # Ensure unique id/name in case of collisions
                if t.name in existing_names:
                    t.id = f"{t.id}_alt"
                    t.name = f"{t.name}Alternative"
                
                all_tasks.append(t)
                existing_names.append(t.name)
                
                # Save task description to codesignal_problems/task_<id>.txt
                filepath = f"{PROBLEMS_DIR}/task_{t.id}.txt"
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(f"TASK NAME: {t.name}\n")
                    f.write(f"TASK ID: {t.id}\n")
                    f.write(f"DESCRIPTION:\n{t.description}\n")
            
            print(f"[+] Successfully gathered and saved {len(tasks)} tasks for category. Total: {len(all_tasks)}")
            
            # Slight sleep to reduce risk of immediate rate limits between categories
            time.sleep(2)
            
        except Exception as e:
            print(f"[!] Critical error gathering batch {i}: {e}")
            print("[*] Continuing with remaining categories...")

    # Trim or check total
    total_gathered = len(all_tasks)
    print(f"\n[Phase 1 Complete] Gathered {total_gathered} problems.")
    
    if total_gathered == 0:
        print("[!] No tasks retrieved. Exiting.")
        sys.exit(1)
        
    # Phase 2: Solve / Audit each problem using Gemini
    print("\n[Phase 2] Beginning Gemini solution & audit loop...")
    for index, task in enumerate(all_tasks, start=1):
        try:
            audit_and_solve_task(task, index, total_gathered)
            # Sleep 1.5-3 seconds between audits to respect rate limits
            time.sleep(random.uniform(1.5, 3.0))
        except Exception as e:
            print(f"[!] Failed to audit/solve task {task.name}: {e}")
            print("[*] Continuing to next task...")
            
    print("\n" + "=" * 60)
    print("CodeSignal Audit Pipeline Completed successfully.")
    print(f"Descriptions stored in: {PROBLEMS_DIR}/")
    print(f"Python solutions stored in: {AUDIT_DIR}/")
    print("=" * 60)

if __name__ == "__main__":
    main()
