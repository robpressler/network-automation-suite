import os
import re
import csv
from datetime import datetime

def load_list_from_csv(filepath):
    """Parses comma-separated values from a text file into a clean list."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        content = f.read().replace('\n', '')
        return [i.strip() for i in content.split(',') if i.strip()]

def load_credentials(filepath):
    """Extracts (user,pass) tuples from the creds.txt format."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        return re.findall(r"\(([^,]+),([^)]+)\)", f.read())

def generate_csv_report(results, prefix="device_report"):
    """Saves the final execution results to a timestamped CSV."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{prefix}_{timestamp}.csv"
    
    fieldnames = ["IP", "Status", "User", "Pass", "Error"]
    with open(filename, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    return filename