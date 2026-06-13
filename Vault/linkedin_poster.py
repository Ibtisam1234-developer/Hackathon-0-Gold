import os
import json
import httpx
import frontmatter
from datetime import datetime
from dotenv import load_dotenv

# Load .env file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

VAULT_ROOT = os.path.dirname(os.path.abspath(__file__))
APPROVED_FOLDER = os.path.join(VAULT_ROOT, "Approved")
DONE_FOLDER = os.path.join(VAULT_ROOT, "Done")
DASHBOARD_FILE = os.path.join(VAULT_ROOT, "Dashboard.md")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")

def update_dashboard(message):
    if not os.path.exists(DASHBOARD_FILE):
        return
    with open(DASHBOARD_FILE, "r", encoding='utf-8') as f:
        lines = f.readlines()
    new_lines = []
    for line in lines:
        if "Recent Activity log:" in line:
            new_lines.append(line)
            new_lines.append(f"  - {message}\n")
        else:
            new_lines.append(line)
    with open(DASHBOARD_FILE, "w", encoding='utf-8') as f:
        f.writelines(new_lines)

def post_to_linkedin(content, access_token, person_id):
    """Posts content to LinkedIn."""
    url = "https://api.linkedin.com/v2/ugcPosts"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }
    payload = {
        "author": f"urn:li:person:{person_id}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": content},
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
    }

    with httpx.Client() as client:
        response = client.post(url, json=payload, headers=headers)

    if response.status_code in [200, 201]:
        post_id = response.json().get("id", "unknown")
        return True, f"success - post id: {post_id}"
    else:
        return False, f"error: {response.status_code} - {response.text}"

def write_log(filename, result):
    os.makedirs(LOGS_FOLDER, exist_ok=True)
    log_file = os.path.join(LOGS_FOLDER, f"linkedin_{datetime.now().strftime('%Y-%m-%d')}.json")
    entry = {
        "timestamp": datetime.now().isoformat(),
        "action": "linkedin_post",
        "file": filename,
        "result": result
    }
    with open(log_file, "a", encoding='utf-8') as f:
        f.write(json.dumps(entry) + "\n")

def process_approved():
    access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")
    person_id = os.getenv("LINKEDIN_PERSON_ID")
    dry_run = os.getenv("DRY_RUN", "true").lower() == "true"

    if not access_token or not person_id:
        print("Error: LinkedIn credentials missing in .env")
        return

    approved_files = [f for f in os.listdir(APPROVED_FOLDER) if f.startswith("LINKEDIN_")]
    if not approved_files:
        print("No approved LinkedIn files to post.")
        return

    for filename in approved_files:
        filepath = os.path.join(APPROVED_FOLDER, filename)
        try:
            post = frontmatter.load(filepath)
            content = post.content
        except Exception as e:
            print(f"Error reading {filename}: {e}")
            continue

        if dry_run:
            print(f"[DRY_RUN] Would post to LinkedIn: {content[:80]}...")
            continue

        print(f"Posting {filename} to LinkedIn...")
        success, result = post_to_linkedin(content, access_token, person_id)

        if success:
            print(f"Successfully posted {filename}")
        else:
            print(f"Failed to post {filename}: {result}")

        write_log(filename, result)
        os.makedirs(DONE_FOLDER, exist_ok=True)
        os.rename(filepath, os.path.join(DONE_FOLDER, filename))
        update_dashboard(f"{'✅' if success else '❌'} LinkedIn post {'published' if success else 'failed'}: {filename}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--process-approved", action="store_true")
    args = parser.parse_args()
    if args.process_approved:
        process_approved()
