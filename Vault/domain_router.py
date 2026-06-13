import os
import json
import yaml

VAULT_ROOT = "Vault"
NEEDS_ACTION = os.path.join(VAULT_ROOT, "Needs_Action")
CONFIG_FILE = "Vault/domain_config.json"

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def classify_task(task_content, metadata):
    config = load_config()

    # Simple classification logic based on sender/domain
    sender = metadata.get("from", "")

    # Check if sender matches personal or business
    is_personal = any(d in sender for d in config["personal"]["email_domains"])
    is_business = any(d in sender for d in config["business"]["email_domains"])

    if is_personal and is_business:
        return "both"
    elif is_business:
        return "business"
    else:
        return "personal"

def route_task(filepath):
    # Read file content and metadata
    with open(filepath, "r") as f:
        # Assuming YAML frontmatter
        content = f.read()

    # Simplified metadata extraction
    metadata = {}
    if content.startswith("---"):
        parts = content.split("---")
        metadata = yaml.safe_load(parts[1])

    domain = classify_task(content, metadata)

    # Add domain tag to metadata
    metadata["domain"] = domain

    # Update file with new metadata
    new_content = "---\n" + yaml.dump(metadata) + "---\n" + parts[2]
    with open(filepath, "w") as f:
        f.write(new_content)

    print(f"Routed {filepath} to {domain} domain.")

# To be integrated with filesystem watcher
