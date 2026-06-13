import os
import time
import shutil
from datetime import datetime, timedelta

VAULT_ROOT = "Vault"
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")
ARCHIVE_FOLDER = os.path.join(VAULT_ROOT, "Archive")
os.makedirs(ARCHIVE_FOLDER, exist_ok=True)

RETENTION_DAYS = {
    "action": 90,
    "system": 180,
    "errors": 180
}

def cleanup():
    now = datetime.now()

    for filename in os.listdir(LOGS_FOLDER):
        filepath = os.path.join(LOGS_FOLDER, filename)

        # Get date from filename
        # Assuming format YYYY-MM-DD or system_YYYY-MM-DD or errors_YYYY-MM-DD
        try:
            date_str = filename.split("_")[-1].replace(".json", "")
            file_date = datetime.strptime(date_str, "%Y-%m-%d")
        except:
            continue

        age = (now - file_date).days

        # Determine retention period
        retention = RETENTION_DAYS["action"]
        if filename.startswith("system"):
            retention = RETENTION_DAYS["system"]
        elif filename.startswith("errors"):
            retention = RETENTION_DAYS["errors"]

        if age > retention:
            # Archive instead of delete
            shutil.move(filepath, os.path.join(ARCHIVE_FOLDER, filename))
            print(f"Archived {filename}")

if __name__ == "__main__":
    cleanup()
