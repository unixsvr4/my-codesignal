import os
import re

def extract_all_tasks():
    input_dir = "my-codesignal-problems"
    output_dir = "codesignal_hard_problems"
    os.makedirs(output_dir, exist_ok=True)
    
    # Regex to find tasks. 
    # Match format: ### N. Task Name (with re.MULTILINE to match line starts)
    task_pattern = re.compile(r"^###\s+(\d+)\.\s+([^\n]+)\n([\s\S]+?)(?=^###\s+\d+\.|\Z)", re.MULTILINE)
    
    files = [f for f in os.listdir(input_dir) if "hard" in f and f.endswith(".md")]
    
    count = 0
    extracted_tasks = []
    
    for filename in sorted(files, key=lambda x: [int(s) if s.isdigit() else s for s in re.split(r'(\d+)', x)]):
        with open(os.path.join(input_dir, filename), "r", encoding="utf-8") as f:
            content = f.read()
            
        tasks = task_pattern.findall(content)
        for task_num_str, task_name, description in tasks:
            task_num = int(task_num_str)
            # Clean trailing things from description if they are comments or unrelated questions at the end of the file
            desc_lines = description.strip().split("\n")
            cleaned_lines = []
            for line in desc_lines:
                if line.strip().startswith("#-"):
                    continue
                cleaned_lines.append(line)
            
            cleaned_description = "\n".join(cleaned_lines).strip()
            
            # Sanitize filename
            safe_name = re.sub(r"[^a-zA-Z0-9_]", "_", task_name.lower().strip())
            # Replace multiple consecutive underscores with a single underscore
            safe_name = re.sub(r"_+", "_", safe_name)
            # Remove trailing underscore
            safe_name = safe_name.strip("_")
            
            filepath = os.path.join(output_dir, f"task_{safe_name}.txt")
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(f"TASK NAME: {task_name.strip()}\n")
                f.write(f"TASK NUMBER: {task_num}\n")
                f.write(f"DESCRIPTION:\n{cleaned_description}\n")
            
            count += 1
            extracted_tasks.append((task_num, task_name, safe_name))
            
    print(f"Extracted {count} tasks to {output_dir}")
    
    # Verify we got 100 tasks
    if count != 100:
        print(f"WARNING: Expected 100 tasks, but found {count}")
    else:
        print("Verification successful: exactly 100 hard tasks extracted.")

if __name__ == "__main__":
    extract_all_tasks()
