import time
import os
import json
import requests
from datetime import datetime

VAULT_ROOT = "Vault"
STATUS_FILE = os.path.join(VAULT_ROOT, "mcp_status.json")
DASHBOARD_FILE = os.path.join(VAULT_ROOT, "Dashboard.md")

# MCP servers to check (URLs assume default ports or local discovery)
MCP_SERVERS = {
    "filesystem": "http://localhost:8080",
    "email": "http://localhost:8081",
    "browser": "http://localhost:8082",
    "calendar": "http://localhost:8083",
    "odoo": "http://localhost:8084",
    "social": "http://localhost:8085"
}

def check_mcp_health():
    status = {"last_checked": datetime.now().isoformat()}
    any_down = False

    for name, url in MCP_SERVERS.items():
        try:
            # Simplified health check - adjust based on actual MCP endpoint
            response = requests.get(f"{url}/health", timeout=5)
            if response.status_code == 200:
                status[name] = "healthy"
            else:
                status[name] = "degraded"
                any_down = True
        except:
            status[name] = "down"
            any_down = True

    with open(STATUS_FILE, "w") as f:
        json.dump(status, f, indent=2)

    if any_down:
        with open(DASHBOARD_FILE, "a") as f:
            f.write(f"\n🔴 MCP health alert: Some servers are DOWN at {datetime.now().isoformat()}\n")

if __name__ == "__main__":
    while True:
        check_mcp_health()
        time.sleep(300) # 5 minutes
