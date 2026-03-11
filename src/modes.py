from .utils import load_credentials

def get_workflow_config(mode, sys_args):
    """
    Translates the Batch Menu choice into the correct 
    credential and cooldown settings.
    """
    # mode 1 = Manual, 2 = Auto-Cycle, 3 = Throttled
    
    if mode == "1":
        # Pulls specific user/pass passed from the batch prompt
        user = sys_args[3] if len(sys_args) > 3 else "admin"
        pw = sys_args[4] if len(sys_args) > 4 else "password"
        creds = [(user, pw)]
        cooldown = 0
        
    elif mode == "2":
        # Standard cycling from the creds.txt file
        creds = load_credentials("data/creds.txt")
        cooldown = 0
        
    elif mode == "3":
        # Cycling from creds.txt + a specific cooldown time
        creds = load_credentials("data/creds.txt")
        cooldown = int(sys_args[3]) if len(sys_args) > 3 else 30
        
    else:
        # Default fallback
        creds = []
        cooldown = 0
        
    return creds, cooldown