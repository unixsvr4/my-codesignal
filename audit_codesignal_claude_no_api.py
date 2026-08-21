import os
import sys
import httpx

# Only your CodeSignal credential is required here
CODESIGNAL_KEY = os.getenv("CODESIGNAL_API_KEY")

if not CODESIGNAL_KEY:
    print("Error: Please set the CODESIGNAL_API_KEY environment variable.")
    sys.exit(1)

CODESIGNAL_GRAPHQL_URL = "https://codesignal.com"
TARGET_TOTAL = 100
BATCH_SIZE = 10 

# GraphQL Query for Workspace Tasks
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

def fetch_batch(cursor=None):
    headers = {
        "Authorization": f"Bearer {CODESIGNAL_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "query": GRAPHQL_QUERY,
        "variables": {"first": BATCH_SIZE, "after": cursor}
    }
    
    with httpx.Client() as client:
        response = client.post(CODESIGNAL_GRAPHQL_URL, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        if "errors" in data:
            raise Exception(f"GraphQL Error: {data['errors']}")
        return data["data"]["companyTasks"]

def main():
    has_next = True
    current_cursor = None
    all_tasks = []
    
    print(f"Starting connection to extract {TARGET_TOTAL} easy problems...")
    
    try:
        while has_next and len(all_tasks) < TARGET_TOTAL:
            result = fetch_batch(current_cursor)
            edges = result.get("edges", [])
            
            for edge in edges:
                if len(all_tasks) < TARGET_TOTAL:
                    all_tasks.append(edge["node"])
            
            page_info = result.get("pageInfo", {})
            has_next = page_info.get("hasNextPage", False)
            current_cursor = page_info.get("endCursor", None)
            
            if not edges:
                break
                
        print(f"Successfully downloaded {len(all_tasks)} problem descriptions.")
        
        # Save descriptions locally so you can upload them to Claude Pro
        os.makedirs("codesignal_problems", exist_ok=True)
        for task in all_tasks:
            filepath = f"codesignal_problems/task_{task['id']}.txt"
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(f"TASK NAME: {task['name']}\n")
                f.write(f"TASK ID: {task['id']}\n")
                f.write(f"DESCRIPTION:\n{task['description']}\n")
                
        print("Done. Check the 'codesignal_problems' folder.")
        
    except Exception as e:
        print(f"Error during extraction: {e}")

if __name__ == "__main__":
    main()
