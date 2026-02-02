# Research Log
## Forensic Artifact Recovery from Local LLMs

### System Information
- Device: MacBook Air M2
- OS: macOS
- Architecture: arm64
- LLM Runtime: Ollama

---

## Baseline Snapshot

Date:
Baseline JSON File: baseline_snapshot_1769162319.json

Observations:
- Ollama runtime is installed.
- No LLM models are installed at baseline.

- No LLM prompts have been executed.
- Baseline snapshot represents a clean pre-interaction system state.

Notes:
This baseline will be used to compare artifacts generated during model installation and controlled LLM execution.

---

## Model Installation Snapshot

- Installed model: phi3:mini
- Ollama server running
- No LLM prompts executed
- Snapshot captured immediately after model installation

Purpose:
To identify forensic artifacts generated solely by local LLM model installation.

---

## Artifact Comparison: Baseline vs Model Installation

Observation:
No new or modified filesystem artifacts were detected between the baseline snapshot and the model-install snapshot.

Interpretation:
This suggests that model installation alone may not introduce immediately distinguishable forensic artifacts under the current snapshot scope.

Note:
Further artifacts are expected during controlled LLM execution.

## Controlled LLM Execution
Execution Start Time: <Tue Jan 27 11:58:47 IST 2026>

Execution End Time: <Tue Jan 27 12:03:09 IST 2026>

---

## Artifact Comparison: Model Installation vs Controlled Execution

Findings:
- New and modified artifacts were observed after controlled LLM execution.
- Log files and metadata timestamps were updated.
- Artifacts correlate with known execution timeframe.

Conclusion:
Active local LLM usage generates identifiable forensic artifacts suitable for investigation and timeline reconstruction.

---

## Usage-Based Forensic Artifact Analysis

After controlled LLM execution, multiple filesystem artifacts were identified.
These include log files and modified model-related metadata.

The presence and modification of these artifacts indicate active local LLM usage
and can be used to reconstruct execution timelines during forensic investigation.

---

## LLM-Based Forensic Interpretation

A local LLM was used to interpret recovered forensic artifacts and generate
a human-readable investigation narrative.

This demonstrates automated forensic reasoning and reporting similar to
commercial investigation tools.

---

