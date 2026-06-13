from mcp.server.fastmcp import FastMCP
from odoo_client import OdooClient
import os

mcp = FastMCP("OdooMCP")
client = OdooClient()

@mcp.tool()
def odoo_get_invoices(state: str = None, limit: int = 10):
    """List invoices from Odoo"""
    return client.get_invoices(state, limit)

@mcp.tool()
def odoo_get_revenue(date_from: str, date_to: str):
    """Get revenue summary"""
    return client.get_revenue_summary(date_from, date_to)

@mcp.tool()
def odoo_create_draft(partner_id: int, lines: list):
    """Create a DRAFT invoice"""
    return client.create_draft_invoice(partner_id, lines)

@mcp.tool()
def odoo_get_partners(limit: int = 10):
    """List partners/contacts"""
    return client.get_partners(limit)

@mcp.tool()
def odoo_get_transactions(date_from: str, date_to: str):
    """Get bank transactions"""
    return client.get_bank_transactions(date_from, date_to)

@mcp.tool()
def odoo_get_expenses(date_from: str, date_to: str):
    """Get expenses"""
    return client.get_expenses(date_from, date_to)

if __name__ == "__main__":
    mcp.run()
