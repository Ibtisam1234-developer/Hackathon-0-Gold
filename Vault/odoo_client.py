import xmlrpc.client
import os
import json
from datetime import datetime

class OdooClient:
    def __init__(self):
        self.use_mock = os.getenv("USE_MOCK_ODOO", "false").lower() == "true"
        if not self.use_mock:
            self.url = os.getenv("ODOO_URL", "http://localhost:8069")
            self.db = os.getenv("ODOO_DB", "company_db")
            self.username = os.getenv("ODOO_USERNAME", "admin")
            self.password = os.getenv("ODOO_PASSWORD", "admin")
            try:
                self.common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
                self.uid = self.common.authenticate(self.db, self.username, self.password, {})
                self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
            except Exception as e:
                print(f"Warning: Could not connect to Odoo: {e}")
                self.use_mock = True

    def log_call(self, method, params, result):
        log_file = f"Vault/Logs/odoo_{datetime.now().strftime('%Y-%m-%d')}.json"
        entry = {
            "timestamp": datetime.now().isoformat(),
            "method": method,
            "params": params,
            "result": result
        }
        with open(log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")

    def get_invoices(self, state=None, limit=10):
        if self.use_mock:
            return [{"id": 1, "name": "INV/2026/001", "amount_total": 2000, "state": "posted", "partner_id": 1}]

        domain = []
        if state:
            domain.append(('state', '=', state))

        result = self.models.execute_kw(self.db, self.uid, self.password, 'account.move', 'search_read',
                                        [domain], {'fields': ['name', 'amount_total', 'state', 'partner_id'], 'limit': limit})
        self.log_call('get_invoices', {'state': state, 'limit': limit}, result)
        return result

    def get_revenue_summary(self, date_from, date_to):
        if self.use_mock:
            return {"total_revenue": 3200, "paid": 1200, "unpaid": 2000}
        return {"total_revenue": 0, "paid": 0, "unpaid": 0}

    def create_draft_invoice(self, partner_id, lines):
        if os.getenv("DRY_RUN") == "true":
            print("[DRY_RUN] Would create draft invoice")
            return None
        return 999 # Dummy ID

    def get_partners(self, limit=10):
        if self.use_mock:
            return [{"id": 1, "name": "Client A", "email": "a@example.com"}]
        result = self.models.execute_kw(self.db, self.uid, self.password, 'res.partner', 'search_read',
                                        [[]], {'fields': ['name', 'email'], 'limit': limit})
        self.log_call('get_partners', {'limit': limit}, result)
        return result

    def get_expenses(self, date_from, date_to):
        return []

    def get_bank_transactions(self, date_from, date_to):
        return []
