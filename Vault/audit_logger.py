import json
import os
from datetime import datetime, timedelta

VAULT_ROOT = "Vault"
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")
os.makedirs(LOGS_FOLDER, exist_ok=True)

def log_action(action_type, actor, target, parameters, approval_status, approved_by, result, error=None, domain="business", dry_run=False):
    log_file = os.path.join(LOGS_FOLDER, f"{datetime.now().strftime('%Y-%m-%d')}.json")
    entry = {
        "timestamp": datetime.now().isoformat(),
        "action_type": action_type,
        "actor": actor,
        "target": target,
        "parameters": parameters,
        "approval_status": approval_status,
        "approved_by": approved_by,
        "result": result,
        "error": error,
        "domain": domain,
        "dry_run": dry_run
    }
    with open(log_file, "a") as f:
        f.write(json.dumps(entry) + "\n")

def log_system_event(event_type, details, severity="info"):
    log_file = os.path.join(LOGS_FOLDER, f"system_{datetime.now().strftime('%Y-%m-%d')}.json")
    entry = {
        "timestamp": datetime.now().isoformat(),
        "event_type": event_type,
        "details": details,
        "severity": severity
    }
    with open(log_file, "a") as f:
        f.write(json.dumps(entry) + "\n")
