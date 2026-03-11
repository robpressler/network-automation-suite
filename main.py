import sys
import csv
import re
import os
from datetime import datetime
from src.orchestrator import run_workflow

# --- Helper Functions ---
def load_list(filepath):
    with open(filepath, 'r') as f:
        content = f.read().replace('\n', '')
        return [i.strip() for i in content.split(',') if i.strip()]

def load_creds(filepath):
    with open(filepath, 'r') as f:
        return re.findall(r"\(([^,]+),([^)]+)\)", f.read())

def main():
    # Example Argument usage: python main.py <mode> <workers> <cooldown/user> <pass>
    mode = sys.argv[1] # 1, 2, or 3
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    
    ips = load_list("data/ips.txt")
    cmds = load_list("data/cmds.txt")
    
    if mode == "1": # Manual
        user = sys.argv[3]
        pw = sys.argv[4]
        creds = [(user, pw)]
        cooldown = 0
    elif mode == "2": # Auto-Cycle
        creds = load_creds("data/creds.txt")
        cooldown = 0
    else: # Throttled
        creds = load_creds("data/creds.txt")
        cooldown = int(sys.argv[3]) if len(sys.argv) > 3 else 30

    results = run_workflow(ips, cmds, creds, workers, cooldown)

    # Save CSV Report
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_name = f"report_{ts}.csv"
    with open(report_name, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["IP", "Status", "User", "Pass", "Error"])
        writer.writeheader()
        writer.writerows(results)
    print(f"\nWorkflow Complete. Report saved to {report_name}")

if __name__ == "__main__":
    main()