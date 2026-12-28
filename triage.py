import json

# Dictionary to store each blocked IP and how many times it was denied
deny_counts = {}

# Read the firewall log file line by line
with open("sample.log", "r") as f:
    for line in f:
        # Ignore normal allowed traffic (filter out the noise)
        if "DENY" not in line:
            continue

        # Split the line into individual parts separated by spaces
        parts = line.split()
        for part in parts:
            if part.startswith("src="):
                ip = part.replace("src=", "")
                # If IP is already in the dict, add 1; otherwise start at 1
                deny_counts[ip] = deny_counts.get(ip, 0) + 1

# Build a clean alert summary for IPs hitting the brute-force threshold
THRESHOLD = 3
alerts = []
for ip, count in deny_counts.items():
    if count >= THRESHOLD:
        alerts.append({
            "source_ip": ip,
            "deny_count": count,
            "severity": "HIGH",
            "reason": f"Repeated DENY events ({count} >= {THRESHOLD})"
        })

# Print the final structured JSON output
output = {
    "total_denied_ips": len(deny_counts),
    "all_counts": deny_counts,
    "alerts": alerts
}
print(json.dumps(output, indent=2))
# Save the structured output to a JSON artifact for downstream tools
with open("report.json", "w") as out_file:
    json.dump(output, out_file, indent=2)

print("Report saved to report.json")