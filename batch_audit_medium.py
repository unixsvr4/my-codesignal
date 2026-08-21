import os
import time
import logging
from google import genai
from google.genai import types
from google.genai.errors import ClientError
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type

# Set up logging to write to 'audit.log'
logging.basicConfig(
    filename="/Users/macman/mygemini/audit_fixed.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    force=True
)
logger = logging.getLogger(__name__)

# Use configured Gemini API key
GEMINI_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=GEMINI_KEY)

@retry(
    wait=wait_exponential(multiplier=5, min=30, max=300), 
    stop=stop_after_attempt(20), 
    retry=retry_if_exception_type((Exception, ClientError))
)
def generate_solution_with_retry(prompt):
    return client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
        )
    )

def audit_task(task_id):
    problems_path = f"codesignal_medium_problems/task_{task_id}.txt"
    audit_path = f"codesignal_medium_audit/task_{task_id}.py"
    
    if os.path.exists(audit_path):
        return
        
    logger.info(f"Auditing medium task: {task_id}")
    print(f"[*] Auditing medium task: {task_id}")
    
    with open(problems_path, "r", encoding="utf-8") as f:
        description = f.read()

    prompt = f"""
    You are an enterprise quality-assurance backend agent auditing our CodeSignal company task repository.
    Review the following programming task description and provide a highly optimized, clean Python 3 solution.
    Do not use complex dependencies or external libraries. Include concise docstrings explaining time and space complexity.
    
    Task Description:
    {description}
    """

    try:
        logger.info(f"Calling API for {task_id}...")
        response = generate_solution_with_retry(prompt)
        logger.info(f"Received response for {task_id}")
        
        with open(audit_path, "w", encoding="utf-8") as f:
            f.write(f'"""\nSolution for: {task_id}\n"""\n\n')
            f.write(response.text)
        logger.info(f"Audit successful: {task_id}")
        print(f"[+] Audit successful: {task_id}")
        time.sleep(1)
        
    except Exception as e:
        logger.error(f"Audit failed for {task_id} after retries: {e}")
        print(f"[!] Audit failed for {task_id}: {e}")

def main():
    logger.info("Audit process starting")
    os.makedirs("codesignal_medium_audit", exist_ok=True)
    
    all_problems = [f.replace("task_", "").replace(".txt", "") for f in os.listdir("codesignal_medium_problems") if f.endswith(".txt")]
    
    for task_id in all_problems:
        audit_task(task_id)
    logger.info("Audit process completed")

if __name__ == "__main__":
    main()
