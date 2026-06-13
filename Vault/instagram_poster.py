import os
import requests
import json
import frontmatter
from datetime import datetime
from dotenv import load_dotenv

# Load .env file explicitly
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

VAULT_ROOT = os.path.dirname(os.path.abspath(__file__))
APPROVED_FOLDER = os.path.join(VAULT_ROOT, "Approved")
DONE_FOLDER = os.path.join(VAULT_ROOT, "Done")
LOGS_FOLDER = os.path.join(VAULT_ROOT, "Logs")

class InstagramPoster:
    def __init__(self):
        self.access_token = os.getenv("META_PAGE_ACCESS_TOKEN")
        self.account_id = os.getenv("INSTAGRAM_BUSINESS_ACCOUNT_ID")
        self.base_url = f"https://graph.facebook.com/v19.0/{self.account_id}"

    def check_approval(self, draft_filename):
        approved_path = os.path.join(APPROVED_FOLDER, draft_filename)
        print(f"DEBUG: Checking for approval at: {approved_path}")
        return os.path.exists(approved_path)

    def create_instagram_post(self, image_url, caption, draft_filename=None):
        if draft_filename and not self.check_approval(draft_filename):
            print(f"HITL Error: {draft_filename} not found in Approved folder.")
            return False

        if os.getenv("DRY_RUN") == "true":
            print(f"[DRY_RUN] Would post to Instagram: {caption}")
            return True

        media_url = f"{self.base_url}/media"
        media_data = {"access_token": self.access_token, "image_url": image_url, "caption": caption}
        media_response = requests.post(media_url, data=media_data)

        if media_response.status_code != 200:
            self._log_action(caption, f"error (media): {media_response.text}")
            return False

        creation_id = media_response.json().get("id")
        publish_url = f"{self.base_url}/media_publish"
        publish_data = {"access_token": self.access_token, "creation_id": creation_id}
        publish_response = requests.post(publish_url, data=publish_data)

        if publish_response.status_code == 200:
            self._log_action(caption, "success")
            return True
        else:
            self._log_action(caption, f"error (publish): {publish_response.text}")
            return False

    def _log_action(self, caption, result):
        os.makedirs(LOGS_FOLDER, exist_ok=True)
        log_file = os.path.join(LOGS_FOLDER, f"instagram_{datetime.now().strftime('%Y-%m-%d')}.json")
        entry = {"timestamp": datetime.now().isoformat(), "caption": caption, "result": result}
        with open(log_file, "a", encoding='utf-8') as f:
            f.write(json.dumps(entry) + "\n")

def process_approved():
    poster = InstagramPoster()
    approved_files = [f for f in os.listdir(APPROVED_FOLDER) if f.startswith("IG_")]
    if not approved_files:
        print("No approved Instagram files to post.")
        return

    for filename in approved_files:
        filepath = os.path.join(APPROVED_FOLDER, filename)
        post = frontmatter.load(filepath)

        # Extract from file
        image_url = post.get('image_url', 'https://picsum.photos/1080.jpg')
        caption = post.content

        print(f"Posting {filename} to Instagram...")
        success = poster.create_instagram_post(image_url, caption, draft_filename=filename)

        if success:
            os.makedirs(DONE_FOLDER, exist_ok=True)
            os.rename(filepath, os.path.join(DONE_FOLDER, filename))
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
