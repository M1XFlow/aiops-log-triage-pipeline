# AIOps Log Triage Pipeline

A Python-based security log triage project that analyses firewall events, filters denied traffic, identifies repeated activity from source IP addresses and generates structured JSON security alerts.

The project also integrates Bandit, a Static Application Security Testing (SAST) tool, through GitHub Actions to automate Python security checks.

## Features

- Firewall log analysis.
- Filtering of denied traffic.
- Source IP extraction and event aggregation.
- Repeated denied-event detection.
- HIGH severity alert generation.
- Structured JSON reporting.
- Automated Bandit SAST checks through GitHub Actions.

## How It Works

1. Reads firewall events from `sample.log`.
2. Filters out normal allowed traffic.
3. Extracts source IP addresses from denied events.
4. Counts denied events for each IP.
5. Applies a detection threshold of three or more denied events.
6. Generates HIGH severity alerts.
7. Exports the results to `report.json`.

## Architecture

```text
sample.log
    |
    v
Python Log Processing
    |
    v
Filter DENY Events
    |
    v
Extract Source IPs
    |
    v
Aggregate Event Counts
    |
    v
Apply Detection Threshold
    |
    v
Generate Security Alerts
    |
    v
JSON Report
```

### CI Security Scanning

GitHub Actions automates the CI workflow, which uses Bandit to scan Python source code for common security issues.

The log triage script and Bandit perform separate functions: one analyses firewall activity, while the other checks the Python code itself.

## Technologies Used

- Python
- JSON
- Bandit SAST
- GitHub Actions
- Firewall Log Analysis
- Continuous Integration (CI)

## Running the Project

Clone the repository:

```bash
git clone https://github.com/M1XFlow/aiops-log-triage-pipeline.git
cd aiops-log-triage-pipeline
```

Run the Python script:

```bash
python triage.py
```

The script processes `sample.log` and generates `report.json`.

## Example Detection

The sample dataset contains repeated denied events from a source IP.

When an IP reaches three or more denied events, the pipeline generates a HIGH severity alert.

Example:

```json
{
  "source_ip": "203.0.113.45",
  "deny_count": 4,
  "severity": "HIGH",
  "reason": "Repeated DENY events (4 >= 3)"
}
```

## Future Improvements

- Configurable detection thresholds.
- Time-based event analysis.
- Multiple severity levels.
- Expanded detection rules.
- Automated testing.
- Improved error handling.

## Disclaimer

This is an educational cybersecurity portfolio project using sample firewall logs. It demonstrates basic security log analysis, automated alert generation and source-code security scanning. It is not intended as a production security monitoring system.
