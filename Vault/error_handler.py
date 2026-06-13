import os
import json
from datetime import datetime

class ErrorHandler:
    def handle_transient_error(self, item_path, error_msg, retry_count):
        # Move back to Needs_Action with metadata
        with open(item_path, "r") as f:
            content = f.read()

        # Add error info to metadata
        new_content = content.replace("---", f"---\nerror: {error_msg}\nretry_count: {retry_count}\nlast_attempt: {datetime.now().isoformat()}")

        with open(item_path, "w") as f:
            f.write(new_content)
        self.log_error("transient", f"Retrying {item_path} - {error_msg}")

    def handle_auth_error(self, service, error_msg):
        # Pause service, update Dashboard.md
        with open("Vault/Dashboard.md", "a") as f:
            f.write(f"\n🔴 AUTH ERROR: {service} token expired at {datetime.now().isoformat()}\n")
        self.log_error("auth", f"Auth failure for {service}")

    def handle_logic_error(self, item_path, error_msg):
        # Quarantine for human review
        quarantine_path = item_path.replace("Needs_Action", "Quarantine")
        os.makedirs("Vault/Quarantine", exist_ok=True)
        os.rename(item_path, quarantine_path)
        self.log_error("logic", f"Quarantined {item_path} - {error_msg}")

    def log_error(self, error_type, details):
        log_file = f"Vault/Logs/errors_{datetime.now().strftime('%Y-%m-%d')}.json"
        entry = {
            "timestamp": datetime.now().isoformat(),
            "type": error_type,
            "details": details
        }
        with open(log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
