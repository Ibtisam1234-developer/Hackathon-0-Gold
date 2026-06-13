# Odoo MCP Skill

This skill enables the AI Employee to interact with Odoo Community Edition for accounting, contacts, and project management.

## Integration
- **Odoo Edition**: 19+ Community
- **API**: External JSON-RPC API
- **MCP Server**: Custom server communicating with Odoo instance
- **DRY_RUN Mode**: Enabled by default for all write operations.

## Available Tools
- `odoo_get_invoices`: List invoices.
- `odoo_get_revenue`: Get revenue summary.
- `odoo_create_draft`: Create a DRAFT invoice.
- `odoo_get_partners`: List contacts.
- `odoo_get_transactions`: List bank transactions.
- `odoo_get_expenses`: List expenses.

## Critical Rules
1. `create_draft_invoice()` must only create DRAFT status invoices.
2. Confirming/posting invoices ALWAYS requires human approval (HITL).
3. Making payments ALWAYS requires human approval (HITL).
4. All write operations check `DRY_RUN=true` first.
5. All API calls must be logged to `/Vault/Logs/odoo_YYYY-MM-DD.json`.
