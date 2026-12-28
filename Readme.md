# AIOps Log Triage Pipeline

A lightweight Python pipeline that ingests raw firewall logs, filters out normal traffic noise, detects potential brute-force IP spikes, and exports structured JSON alerts ready for SIEMs, webhooks, or LLM summarization.

## How It Works
1. **Ingest:** Reads raw firewall/SSH log lines from `sample.log`.
2. **Filter:** Drops `ALLOW` traffic to reduce alert fatigue.
3. **Count & Triage:** Extracts `src=<ip>` fields, aggregates `DENY` counts in a dictionary, and flags any IP hitting the configurable threshold (`THRESHOLD = 3`) as `HIGH` severity.
4. **Export:** Prints the summary and saves a structured artifact to `report.json`.

## Usage
```bash
python triage.py