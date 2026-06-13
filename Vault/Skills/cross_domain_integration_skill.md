# Cross-Domain Integration Skill

This skill enables the AI Employee to manage both Personal and Business domains within a unified system.

## Domain Definitions
- **Personal**: Gmail, WhatsApp (friends/family), personal banking, personal calendar.
- **Business**: LinkedIn, Facebook, Instagram, Twitter/X, Odoo (invoices/payments), client communications, projects.

## Routing Logic
- All incoming items in `/Needs_Action/` are scanned by `domain_router.py`.
- Items are classified as `personal`, `business`, or `both`.
- Items are tagged with `domain: <tag>` in the metadata.
- Routed to handlers:
    - `personal_handler.py`
    - `business_handler.py`
    - `both_handler.py`

## Configuration
- `domain_config.json` defines email domains, WhatsApp contact categories, and bank account IDs for each domain.
