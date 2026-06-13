import os
import time
import frontmatter
from datetime import datetime

VAULT_ROOT = "Vault"
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
IN_PROGRESS = os.path.join(VAULT_ROOT, "In_Progress")
PLANS_FOLDER = os.path.join(VAULT_ROOT, "Plans")
DONE_FOLDER = os.path.join(VAULT_ROOT, "Done")

def run_reasoning_loop():
    print("Running reasoning loop...")

    # 1. Scan /Needs_Action/
    files = [f for f in os.listdir(NEEDS_ACTION) if f.endswith(".md")]

    for filename in files:
        file_path = os.path.join(NEEDS_ACTION, filename)

        # 2. Claim item (move to /In_Progress/)
        in_progress_path = os.path.join(IN_PROGRESS, filename)
        if os.path.exists(in_progress_path):
            print(f"Task already in progress: {filename}")
            continue
        os.rename(file_path, in_progress_path)
        print(f"Claimed task: {filename}")

        # 3. Create Plan.md
        plan_filename = f"PLAN_{filename}_{datetime.now().strftime('%Y%m%d%H%M%S')}.md"
        plan_path = os.path.join(PLANS_FOLDER, plan_filename)

        plan_content = f"""---
created: {datetime.now().isoformat()}
source_file: {filename}
status: in_progress
requires_approval: no
---
## Objective
Process {filename}

## Steps
- [ ] Step 1: Analyze {filename}
- [ ] Step 2: Execute actions
- [ ] Step 3: Move to Done

## Approval Required
None

## Estimated Completion
10 minutes
"""
        with open(plan_path, "w") as f:
            f.write(plan_content)
        print(f"Created plan: {plan_filename}")

        # 7. Move completed items to /Done/ (Simplified logic for now)
        # os.rename(in_progress_path, os.path.join(DONE_FOLDER, filename))
        # print(f"Moved {filename} to Done")

if __name__ == "__main__":
    run_reasoning_loop()
