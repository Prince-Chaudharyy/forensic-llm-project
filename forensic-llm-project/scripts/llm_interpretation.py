import subprocess
from pathlib import Path

report_file = Path("reports/model_install_vs_post_execution.txt")

with open(report_file) as f:
    artifacts = f.read()

prompt = f"""
You are a digital forensics analyst.

The following artifacts were recovered after controlled local LLM usage:

{artifacts}

Explain:
1. What these artifacts indicate
2. Whether they prove local LLM usage
3. How an investigator could use them in a forensic timeline

Write in a professional forensic report style.
"""

process = subprocess.Popen(
    ["ollama", "run", "phi3:mini"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

output, _ = process.communicate(prompt)

print("\n=== LLM Forensic Interpretation ===\n")
print(output)

