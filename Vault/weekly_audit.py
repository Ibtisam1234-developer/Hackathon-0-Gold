import os
import json
import yaml
from datetime import datetime, timedelta
from odoo_client import OdooClient
from social_summary_generator import generate_social_summary

VAULT_ROOT = "Vault"
BUSINESS_GOALS = os.path.join(VAULT_ROOT, "Business_Goals.md")
DONE_FOLDER = os.path.join(VAULT_ROOT, "Done")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")

def generate_ceo_briefing():
    # 1. Data Collection
    client = OdooClient()
    # Mock data collection for briefing
    revenue = 3200
    unpaid_invoices = 2

    # Generate Briefing Markdown
    date_str = datetime.now().strftime("%Y-%m-%d")
    briefing_file = os.path.join(VAULT_ROOT, f"Briefings/{date_str}_Monday_Briefing.md")

    with open(briefing_file, "w") as f:
        f.write(f"""---
generated: {datetime.now().isoformat()}
---
# Monday Morning CEO Briefing
## Executive Summary
Revenue is on track. Key focus on overdue invoices.

## Revenue
| Metric | Amount |
|---|---|
| Weekly Revenue | ${revenue} |
| Unpaid Invoices | {unpaid_invoices} |

## Proactive Suggestions
1. Client B invoice overdue.
""")
    print(f"Briefing generated at {briefing_file}")

if __name__ == "__main__":
    generate_ceo_briefing()
