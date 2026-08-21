import os
import re

def extract_all_tasks():
    input_dir = "my-codesignal"
    output_dir = "codesignal_medium_problems"
    os.makedirs(output_dir, exist_ok=True)
    
    # Regex to find tasks. 
    # The tasks seem to be in numbered format like: ### 1. Task Name
    # Need to handle the fact that multiple tasks are in one file.
    
    # Updated regex to match the format: ### N. Task Name
    task_pattern = re.compile(r"###\s+\d+\.\s+(.+)\n([\s\S]+?)(?=\n###\s+\d+\.|\Z)")
    
    files = [f for f in os.listdir(input_dir) if "medium" in f and f.endswith(".md")]
    
    count = 0
    for filename in files:
        with open(os.path.join(input_dir, filename), "r", encoding="utf-8") as f:
            content = f.read()
            
        tasks = task_pattern.findall(content)
        for task_name, description in tasks:
            # Sanitize filename
            safe_name = re.sub(r"[^a-zA-Z0-9_]", "_", task_name.lower().strip())
            filepath = os.path.join(output_dir, f"task_{safe_name}.txt")
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(f"TASK NAME: {task_name.strip()}\n")
                f.write(f"DESCRIPTION:\n{description.strip()}\n")
            count += 1
            
    print(f"Extracted {count} tasks to {output_dir}")

if __name__ == "__main__":
    extract_all_tasks()
