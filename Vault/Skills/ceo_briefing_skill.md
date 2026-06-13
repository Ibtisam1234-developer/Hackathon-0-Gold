# CEO Briefing Skill

This skill automates the weekly business and accounting audit, generating a comprehensive Monday Morning CEO Briefing for the Personal AI Employee.

## Trigger
- Every Sunday at 11:00 PM (configured in `schedule_config.json`).

## Process
1. **Data Collection**: Gather goals, Odoo revenue/expense/invoice data, social media metrics, completed tasks from `/Done/`, and transaction logs.
2. **Subscription Audit**: Analyze bank transactions against `SUBSCRIPTION_PATTERNS` to flag cost increases, duplicates, or inactivity.
3. **Bottleneck Detection**: Compare `planned_completion` vs `actual_completion` for tasks to detect workflow delays.
4. **Briefing Generation**: Generate `/Vault/Briefings/<YYYY-MM-DD>_Monday_Briefing.md` with executive summary, revenue tables, task/bottleneck analysis, social performance, subscription audit, and proactive suggestions.
5. **Post-Briefing**: Update `Dashboard.md` and move briefing to archive if necessary.
