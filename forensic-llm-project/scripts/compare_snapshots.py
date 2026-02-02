import json
from pathlib import Path

def extract_files(snapshot):
    collected = {}

    def recurse(obj):
        if isinstance(obj, dict):
            if "files" in obj and isinstance(obj["files"], dict):
                for path, meta in obj["files"].items():
                    collected[path] = meta
            for v in obj.values():
                recurse(v)

    recurse(snapshot)
    return collected


baseline_file = Path("data/baseline/baseline_iteration2.json")
model_install_file = Path("data/baseline/post_execution_iteration2.json")


with open(baseline_file, "r") as f:
    baseline = json.load(f)

with open(model_install_file, "r") as f:
    model_install = json.load(f)

baseline_files = extract_files(baseline)
model_files = extract_files(model_install)

baseline_paths = set(baseline_files.keys())
model_paths = set(model_files.keys())

new_files = model_paths - baseline_paths
modified_files = []

for path in baseline_paths & model_paths:
    if baseline_files[path] != model_files[path]:
        modified_files.append(path)

print("\n=== New Artifacts Created After Model Installation ===")
for f in sorted(new_files):
    print(f)

print("\n=== Modified Artifacts After Model Installation ===")
for f in sorted(modified_files):
    print(f)


