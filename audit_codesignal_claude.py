# pip install claude-agent-sdk httpx
# export ANTHROPIC_API_KEY="your-anthropic-key-here"
# export CODESIGNAL_API_KEY="your-codesignal-key-here"
#
import os
import sys
import httpx
from claude_agent import Agent, tools
from claude_agent.custom_tools import tool

# Verify standard environment variables
if not os.getenv("ANTHROPIC_API_KEY") or not os.getenv("CODESIGNAL_API_KEY"):
    print("Error: Please set ANTHROPIC_API_KEY and CODESIGNAL_API_KEY variables.")
    sys.exit(1)

CODESIGNAL_GRAPHQL_URL = "https://codesignal.com"

@tool
async def fetch_codesignal_audit_batch(limit: int = 10, cursor: str = None) -> dict:
    """
    Fetches a slice of easy programming challenges from the company assessment workspace.
    Use this to paginate through the repository systematically using cursors.

    Args:
        limit (int): Number of tasks to fetch in this batch. Max is 10.
        cursor (str): Optional endCursor from the previous page info to get the next page.

    Returns:
        dict: A payload containing task objects, hasNextPage boolean, and the next endCursor string.
    """
    query = """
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

    headers = {
        "Authorization": f"Bearer {os.getenv('CODESIGNAL_API_KEY')}",
        "Content-Type": "application/json"
    }

    payload = {
        "query": query,
        "variables": {
            "first": min(limit, 10), # Enforce safety limits per network request
            "after": cursor
        }
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(CODESIGNAL_GRAPHQL_URL, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()

            if "errors" in data:
                return {"error": "GraphQL Error Block Present", "details": data["errors"]}

            tasks_data = data.get("data", {}).get("companyTasks", {})
            edges = tasks_data.get("edges", [])
            page_info = tasks_data.get("pageInfo", {})

            # Simplify response format for the LLM context window
            return {
                "tasks": [edge["node"] for edge in edges],
                "hasNextPage": page_info.get("hasNextPage", False),
                "endCursor": page_info.get("endCursor", None)
            }

        except Exception as e:
            return {"error": f"Network execution failed: {str(e)}"}

def main():
    # Initialize the Agent with our custom endpoint tool and native file writing tools
    agent = Agent(
        tools=[fetch_codesignal_audit_batch, tools.file_write],
        system_prompt=(
            "You are an enterprise assessment auditing engineer. Your objective is to audit "
            "exactly 100 'EASY' problems from the company CodeSignal workspace repository.\n\n"
            "Execution Workflow Rules:\n"
            "1. Call `fetch_codesignal_audit_batch` with a limit of 10 tasks.\n"
            "2. For every task returned, read the description carefully, write an optimized Python 3 solution, "
            "and save it to a file named 'codesignal_audit/task_<id>.py' using your file writing tool.\n"
            "3. Extract the `endCursor` and check `hasNextPage` from the results.\n"
            "4. If `hasNextPage` is true and you have not yet hit your total target of 100 tasks, repeat the process "
            "by passing the `endCursor` into the next fetch function call.\n"
            "5. Stop immediately once you have written files for 100 separate problem IDs."
        )
    )

    user_prompt = "Execute the verification pipeline: Fetch, solve, and store 100 easy programming problems from our repository."
    print("Launching Claude Agent audit orchestration pipeline...\n")

    # Run the autonomous tool loop
    summary_report = agent.run(user_prompt)

    print("\n--- Pipeline Run Summary ---")
    print(summary_report)

if __name__ == "__main__":
    main()
