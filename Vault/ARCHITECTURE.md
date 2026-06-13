# System Architecture — Personal AI Employee (Gold Tier)

## Components
- **Orchestrator**: Core loop managing watchers and processes.
- **Vault**: Source of truth (filesystem).
- **Skills**: Reusable agent playbooks.
- **MCP Servers**: Interface layer for Odoo, Social, Email, etc.
- **Ralph Loop**: Autonomous multi-step execution.

## Data Flow
[Needs_Action] -> [Domain Router] -> [Handler] -> [Approval] -> [Execution] -> [Done/Logs]
