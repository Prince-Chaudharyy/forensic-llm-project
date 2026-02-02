import os
import json
import platform
import getpass
import time
from datetime import datetime

# Paths to capture
FORENSIC_PATHS = {
    "ollama": os.path.expanduser("~/.ollama"),
    "logs": os.path.expanduser("~/Library/Logs")
}

OUTPUT_DIR = "data/baseline"
os.makedirs(OUTPUT_DIR, exist_ok=True)

snapshot = {
    "snapshot_type": "baseline",
    "timestamp": datetime.utcnow().isoformat() + "Z",
    "system": {
        "os": platform.system(),
        "os_version": platform.mac_ver()[0],
        "machine": platform.machine(),
        "user": getpass.getuser()
    },
    "paths": {}
}

def scan_directory(base_path):
    records = []
    if not os.path.exists(base_path):
        return records

    for root, dirs, files in os.walk(base_path):
        for file in files:
            try:
                path = os.path.join(root, file)
                stat = os.stat(path)
                records.append({
                    "path": path,
                    "size_bytes": stat.st_size,
                    "modified_time": time.ctime(stat.st_mtime)
                })
            except Exception as e:
                records.append({
                    "path": path,
                    "error": str(e)
                })
    return records

for label, path in FORENSIC_PATHS.items():
    snapshot["paths"][label] = {
        "base_path": path,
        "files": scan_directory(path)
    }

output_file = os.path.join(
    OUTPUT_DIR,
    f"baseline_snapshot_{int(time.time())}.json"
)

with open(output_file, "w") as f:
    json.dump(snapshot, f, indent=4)

print(f"[+] Baseline snapshot saved to {output_file}")
