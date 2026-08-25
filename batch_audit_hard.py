import os
import time
import logging
from google import genai
from google.genai import types
from google.genai.errors import ClientError
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type

# Set up logging to write to 'audit_hard_run.log'
logging.basicConfig(
    filename="/Users/macman/mygemini/audit_hard_run.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    force=True
)
logger = logging.getLogger(__name__)

# Use configured Gemini API key
GEMINI_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=GEMINI_KEY)

@retry(
    wait=wait_exponential(multiplier=3, min=5, max=60), 
    stop=stop_after_attempt(10), 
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
    problems_path = f"codesignal_hard_problems/task_{task_id}.txt"
    audit_path = f"codesignal_hard_audit/task_{task_id}.py"
    
    if os.path.exists(audit_path):
        logger.info(f"Task {task_id} already audited, skipping.")
        return
        
    logger.info(f"Auditing hard task: {task_id}")
    print(f"[*] Auditing hard task: {task_id}")
    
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
        
        # Strip codeblock wrappers if any to keep python file clean
        code_text = response.text.strip()
        if code_text.startswith("```python"):
            code_text = code_text[len("```python"):].strip()
        if code_text.endswith("```"):
            code_text = code_text[:-3].strip()
            
        with open(audit_path, "w", encoding="utf-8") as f:
            f.write(f'"""\nSolution for: {task_id}\n"""\n\n')
            f.write(code_text)
        logger.info(f"Audit successful: {task_id}")
        print(f"[+] Audit successful: {task_id}")
        time.sleep(1)
        
    except Exception as e:
        logger.error(f"Audit failed for {task_id} after retries: {e}")
        print(f"[!] Audit failed for {task_id}: {e}")

def main():
    logger.info("Hard Audit process starting")
    os.makedirs("codesignal_hard_audit", exist_ok=True)
    
    all_problems = [f.replace("task_", "").replace(".txt", "") for f in os.listdir("codesignal_hard_problems") if f.endswith(".txt")]
    
    # Sort problems to audit them in an organized manner
    all_problems.sort()
    
    total = len(all_problems)
    print(f"Starting audit for {total} hard problems...")
    
    for idx, task_id in enumerate(all_problems, 1):
        print(f"[{idx}/{total}] Processing...")
        audit_task(task_id)
        
    logger.info("Hard Audit process completed")
    print("[+] All done!")

if __name__ == "__main__":
    main()
