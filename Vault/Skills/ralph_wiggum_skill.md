# Ralph Wiggum Loop Skill

The Ralph Wiggum pattern enables the AI Employee to autonomously execute multi-step tasks by iterating until a completion condition is met, rather than stopping after a single action.

## Core Concepts
- **Iteration Management**: The loop tracks progress through `current_iteration` and `max_iterations`.
- **State Tracking**: State is persisted in `/Vault/ralph_state/<task_id>.json`.
- **Completion Strategies**:
  1. **Promise-based**: The agent outputs a specific string (e.g., `<promise>TASK_COMPLETE</promise>`) to signal completion.
  2. **File-based**: The system checks if a specific task file has been moved to `/Done/` or the destination folder.

## Integration
- `ralph_loop_manager.py` provides the interface to start and manage loops.
- `Orchestrator.py` triggers these tasks on schedules or upon detecting new needs.

## Standard Tasks
- `process_needs_action`: Clears `/Needs_Action/`.
- `weekly_audit_full`: Runs the full audit and generates the CEO Briefing.
- `invoice_flow`: Manages an invoice from detection to submission.
- `social_campaign`: Manages drafting to posting flow for social content.
