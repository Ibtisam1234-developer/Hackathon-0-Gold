import os
from odoo_client import OdooClient

# Force live connection
os.environ["USE_MOCK_ODOO"] = "false"
os.environ["ODOO_URL"] = "http://localhost:8069"
os.environ["ODOO_DB"] = "gold_tier"
os.environ["ODOO_USERNAME"] = "admin"
os.environ["ODOO_PASSWORD"] = "ibtisam"

print("Attempting to connect to live Odoo database: gold_tier...")

try:
    client = OdooClient()
    partners = client.get_partners(limit=5)
    print("Successfully connected!")
    print(f"Partners found: {partners}")
except Exception as e:
    print(f"Connection failed: {e}")
