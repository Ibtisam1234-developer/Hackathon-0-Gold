# Audit Logging Skill

This skill ensures comprehensive tracking of all system actions for auditability, security, and debugging.

## Core Components
- `audit_logger.py`: Provides `log_action` and `log_system_event` functions.
- `vault_cleanup.py`: Manages log retention and archiving to `/Vault/Archive/`.

## Log Retention Policy
- Action logs (`/Logs/YYYY-MM-DD.json`): 90 days.
- System logs (`/Logs/system_*.json`): 180 days.
- Error logs (`/Logs/errors_*.json`): 180 days.
- Briefings (`/Briefings/`): 52 weeks (1 year).

## How to Query Logs
- Use standard JSON parsing tools to analyze log files.
- Example: Filter actions by type, domain, or timestamp to troubleshoot failures or review approvals.
