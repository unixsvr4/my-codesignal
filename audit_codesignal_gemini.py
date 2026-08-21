# pip install google-genai httpx
#
import os
import sys
import httpx
from google import genai
from google.genai import types

# 1. Configuration Check
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
CODESIGNAL_KEY = os.getenv("CODESIGNAL_API_KEY")

if not GEMINI_KEY or not CODESIGNAL_KEY:
    print("Error: Please set GEMINI_API_KEY and CODESIGNAL_API_KEY environment variables.")
    sys.exit(1)

# Initialize the official Google Gen AI Client
ai_client = genai.Client(api_key=GEMINI_KEY)

CODESIGNAL_GRAPHQL_URL = "https://codesignal.com"
TARGET_TOTAL = 100
BATCH_SIZE = 10  # Low batch size to ensure network stability and rate limit compliance

# 2. GraphQL Query for Cursor-Based Pagination
GRAPHQL_QUERY = """
query AuditCompanyTasks($first: Int!, $after: String) {
  companyTasks(first: $first, after: $after, filter: { difficulty: "EASY" }) {
    pageInfo {
      hasNextPage
      endCursor
    }
    edges {
      node {
        id
        name
        description
      }
    }
  }
}
"""

def fetch_task_batch(cursor=None):
    """Fetches a small slice of easy tasks from the enterprise API."""
    headers = {
        "Authorization": f"Bearer {CODESIGNAL_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "query": GRAPHQL_QUERY,
        "variables": {
            "first": BATCH_SIZE,
            "after": cursor
        }
    }
    
    with httpx.Client() as client:
        response = client.post(CODESIGNAL_GRAPHQL_URL, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        # Check for GraphQL specific errors in the payload
        if "errors" in data:
            raise Exception(f"GraphQL Errors: {data['errors']}")
            
        return data["data"]["companyTasks"]

def audit_and_solve_task(task):
    """Sends a single task description to Gemini to generate an optimized Python solution."""
    task_id = task.get("id")
    task_name = task.get("name")
    description = task.get("description")
    
    print(f"[*] Auditing Task [{task_id}]: '{task_name}'...")
    
    prompt = f"""
    You are an enterprise quality-assurance backend agent auditing our current company task repository.
    Review the following programming task description and provide a highly optimized, clean Python 3 solution.
    Include concise docstrings explaining time and space complexity.
    
    Task Name: {task_name}
    Description:
    {description}
    """
    
    # Generate the solution using the recommended, fast flash model
    response = ai_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2, # Low temperature for reliable, deterministic code generation
        )
    )
    
    # Save the output locally into an audit directory
    os.makedirs("codesignal_audit", exist_ok=True)
    filename = f"codesignal_audit/task_{task_id}.py"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f'"""\nSolution for: {task_name}\nTask ID: {task_id}\n"""\n\n')
        f.write(response.text)
    
    print(f"[+] Saved vetted Python solution to {filename}\n")

def main():
    has_next = True
    current_cursor = None
    all_fetched_tasks = []
    
    print(f"Starting audit pipeline to collect and evaluate {TARGET_TOTAL} easy problems...\n")
    
    try:
        while has_next and len(all_fetched_tasks) < TARGET_TOTAL:
            print(f"Fetching next {BATCH_SIZE} tasks (Current total collected: {len(all_fetched_tasks)})...")
            result = fetch_task_batch(current_cursor)
            
            edges = result.get("edges", [])
            for edge in edges:
                if len(all_fetched_tasks) >= TARGET_TOTAL:
                    break
                all_fetched_tasks.append(edge["node"])
                
            page_info = result.get("pageInfo", {})
            has_next = page_info.get("hasNextPage", False)
            current_cursor = page_info.get("endCursor", None)
            
            if not edges:
                print("No more tasks returned by the workspace endpoint.")
                break
                
        print(f"\nSuccessfully collected {len(all_fetched_tasks)} tasks. Beginning Gemini evaluation loop...")
        
        # Process the accumulated tasks structurally
        for index, task in enumerate(all_fetched_tasks, start=1):
            print(f"Processing {index}/{len(all_fetched_tasks)}:")
            audit_and_solve_task(task)
            
        print("Audit Pipeline Execution Complete.")
        
    except Exception as e:
        print(f"\n[!] Pipeline halted due to error: {e}")

if __name__ == "__main__":
    main()
