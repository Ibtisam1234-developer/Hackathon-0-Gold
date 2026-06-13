import time
import os
import json
from datetime import datetime, timedelta
from odoo_client import OdooClient

VAULT_ROOT = "Vault"
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
SYNC_LOGS = os.path.join(VAULT_ROOT, "Accounting/Odoo_Sync")
os.makedirs(SYNC_LOGS, exist_ok=True)

def sync_odoo():
    client = OdooClient()
    print("Syncing Odoo data...")

    # 1. New unpaid invoices
    unpaid_invoices = client.get_invoices(state="posted") # simplified state check
    for inv in unpaid_invoices:
        # Check if actually unpaid, logic here
        filename = f"ODOO_INVOICE_{inv['id']}.md"
        filepath = os.path.join(NEEDS_ACTION, filename)
        if not os.path.exists(filepath):
            with open(filepath, "w") as f:
                f.write(f"---\ntype: odoo_invoice\nid: {inv['id']}\n---\nInvoice {inv['name']} is unpaid.")

    # 2. Daily summary
    summary_file = os.path.join(SYNC_LOGS, f"sync_{datetime.now().strftime('%Y-%m-%d')}.md")
    with open(summary_file, "a") as f:
        f.write(f"{datetime.now().isoformat()} - Sync complete\n")

if __name__ == "__main__":
    while True:
        sync_odoo()
        time.sleep(600) # 10 minutes
