from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from .engine import run_ssh_task

def run_workflow(ips, cmds, creds_list, workers, cooldown=0):
    """
    Logic for cycling credentials and applying cooldowns.
    Used for both Auto-Cycle and Throttled modes.
    """
    remaining_ips = list(set(ips))
    final_results = []

    for user, pw in creds_list:
        if not remaining_ips:
            break
        
        print(f"\n[*] Attempting credentials ({user}) against {len(remaining_ips)} devices...")
        successful_this_round = []

        with ThreadPoolExecutor(max_workers=workers) as executor:
            futures = {executor.submit(run_ssh_task, ip, user, pw, cmds): ip for ip in remaining_ips}
            
            for future in as_completed(futures):
                success, data = future.result()
                if success:
                    print(f"  [+] DONE: {data['IP']}")
                    successful_this_round.append(data["IP"])
                else:
                    print(f"  [-] FAIL: {data['IP']} ({data['Error']})")
                final_results.append(data)

        # Remove successful IPs so they aren't hit by the next password set
        for ip in successful_this_round:
            remaining_ips.remove(ip)

        if cooldown > 0 and remaining_ips:
            print(f"Cooldown active: Waiting {cooldown}s before next credential set...")
            time.sleep(cooldown)

    # Tag remaining failures
    for ip in remaining_ips:
        final_results.append({"IP": ip, "Status": "FAILED", "User": "N/A", "Pass": "N/A", "Error": "Creds Exhausted"})

    return final_results