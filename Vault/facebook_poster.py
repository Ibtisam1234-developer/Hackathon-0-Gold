import os
import requests
import json
from datetime import datetime
from dotenv import load_dotenv

# Load .env file explicitly
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

VAULT_ROOT = os.path.dirname(os.path.abspath(__file__))

class FacebookPoster:
    def __init__(self):
        self.access_token = os.getenv("META_PAGE_ACCESS_TOKEN")
        self.page_id = os.getenv("FACEBOOK_PAGE_ID")
        self.api_url = f"https://graph.facebook.com/v19.0/{self.page_id}/feed"

    def check_approval(self, draft_filename):
        # Explicit path to Vault/Approved
        base_dir = os.path.dirname(os.path.abspath(__file__))
        approved_path = os.path.join(base_dir, "Approved", draft_filename)
        print(f"DEBUG: Checking for approval at: {approved_path}")
        file_exists = os.path.exists(approved_path)
        print(f"DEBUG: File exists: {file_exists}")
        if not file_exists:
             approved_dir = os.path.join(base_dir, "Approved")
             print(f"DEBUG: Listing directory {approved_dir}: {os.listdir(approved_dir)}")
        return file_exists

    def create_facebook_post(self, message=None, image_url=None, draft_filename=None):
        # Enforce HITL: Only proceed if file is in Approved folder
        if draft_filename and not self.check_approval(draft_filename):
            print(f"HITL Error: {draft_filename} not found in Approved folder.")
            return False

        # Read content from file if provided
        if draft_filename:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            filepath = os.path.join(base_dir, "Approved", draft_filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                # Simple extraction of post content after the header
                content = f.read()
                if "---" in content:
                    parts = content.split("---")
                    if len(parts) >= 3:
                        message = parts[2].strip()
                    else:
                        message = content
                else:
                    message = content

        if not message:
            print("Error: No message content provided or found in file.")
            return False

        dry_run = os.getenv("DRY_RUN")
        print(f"DEBUG: DRY_RUN value: {dry_run}")
        if dry_run == "true":
            print(f"[DRY_RUN] Would post to Facebook: {message}")
            return True

        params = {
            "access_token": self.access_token,
            "message": message
        }
        if image_url:
            params["link"] = image_url

        print(f"DEBUG: API URL: {self.api_url}")
        print(f"DEBUG: Params: {params}")
        response = requests.post(self.api_url, params=params)

        if response.status_code == 200:
            self._log_action(message, "success")
            return True
        else:
            self._log_action(message, f"error: {response.text}")
            return False

    def _log_action(self, message, result):
        log_dir = os.path.join(VAULT_ROOT, "Logs")
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, f"facebook_{datetime.now().strftime('%Y-%m-%d')}.json")
        entry = {
            "timestamp": datetime.now().isoformat(),
            "message": message,
            "result": result
        }
        with open(log_file, "a", encoding='utf-8') as f:
            f.write(json.dumps(entry) + "\n")

def process_approved():
    poster = FacebookPoster()
    approved_dir = os.path.join(VAULT_ROOT, "Approved")
    print(f"DEBUG: Checking directory: {approved_dir}")

    approved_files = [f for f in os.listdir(approved_dir) if f.startswith("FACEBOOK_")]
    print(f"DEBUG: Files found: {approved_files}")

    if not approved_files:
        print("No approved Facebook files to post.")
        return

    for filename in approved_files:
        print(f"Posting {filename} to Facebook...")
        success = poster.create_facebook_post(draft_filename=filename)

        if success:
            dest = os.path.join(VAULT_ROOT, "Done", filename)
            os.makedirs(os.path.join(VAULT_ROOT, "Done"), exist_ok=True)
            os.rename(os.path.join(approved_dir, filename), dest)
            print(f"Successfully posted {filename}")
        else:
            print(f"Failed to post {filename}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--process-approved", action="store_true")
    args = parser.parse_args()
    if args.process_approved:
        process_approved()
