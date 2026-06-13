# Multi-MCP Server Architecture Skill

This skill manages the configuration and health monitoring of all MCP servers utilized by the Personal AI Employee.

## Architecture
- All MCP servers are registered in `~/.config/claude-code/mcp.json`.
- A unified `social_mcp_server.py` handles Facebook, Instagram, and Twitter/X operations.
- `mcp_health_checker.py` monitors server status and writes to `/Vault/mcp_status.json`.

## Configuration
- Update `mcp.json` to include all required servers (filesystem, email, browser, calendar, odoo, social).

## Health Monitoring
- `mcp_health_checker.py` pings servers every 5 minutes.
- Alerts are written to `Dashboard.md` if any server is down.
- Orchestrator.py manages the health checker process.
