import paramiko
import socket
import time
import os
from datetime import datetime

def run_ssh_task(ip, username, password, commands, output_dir="outputs"):
    """
    Standardized SSH execution engine for Cisco/Fortinet.
    Returns (Success_Bool, Result_Dict)
    """
    result = {"IP": ip, "Status": "FAILED", "User": username, "Pass": password, "Error": ""}
    local_buffer = f"--- Result for {ip} ---\n"
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(15)
        sock.connect((ip, 22))

        transport = paramiko.Transport(sock)
        transport.local_version = "SSH-2.0-OpenSSH_for_Windows_9.5"
        transport.start_client(timeout=15)
        transport.auth_password(username, password)

        if not transport.is_authenticated():
            result["Error"] = "Auth Failed"
            return False, result

        channel = transport.open_session()
        channel.invoke_shell()
        time.sleep(2)

        # Standard terminal prep for Fortinet/Cisco
        channel.send("terminal length 0\n")
        channel.send("config system console\nset output standard\nend\n")
        
        for cmd in commands:
            channel.send(f"{cmd}\n")
            time.sleep(1)
            while channel.recv_ready():
                local_buffer += channel.recv(65535).decode(errors='ignore')

        # Save individual device log
        os.makedirs(output_dir, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        with open(f"{output_dir}/{ip}_{ts}.txt", "w", encoding="utf-8") as f:
            f.write(local_buffer)

        result["Status"] = "SUCCESS"
        transport.close()
        return True, result

    except Exception as e:
        result["Error"] = str(e)
        return False, result