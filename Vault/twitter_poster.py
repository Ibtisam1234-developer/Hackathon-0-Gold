import os
import tweepy
import json
from datetime import datetime
from dotenv import load_dotenv

# Load .env file explicitly
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

VAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class TwitterPoster:
    def __init__(self):
        self.client = tweepy.Client(
            bearer_token=os.getenv("TWITTER_BEARER_TOKEN"),
            consumer_key=os.getenv("TWITTER_API_KEY"),
            consumer_secret=os.getenv("TWITTER_API_SECRET"),
            access_token=os.getenv("TWITTER_ACCESS_TOKEN"),
            access_token_secret=os.getenv("TWITTER_ACCESS_SECRET")
        )

    def check_approval(self, draft_filename):
        # Explicit path to Vault/Approved
        base_dir = os.path.dirname(os.path.abspath(__file__))
        approved_path = os.path.join(base_dir, "Approved", draft_filename)
        print(f"DEBUG: Checking for approval at: {approved_path}")
        return os.path.exists(approved_path)

    def post_tweet(self, text=None, reply_to_id=None, draft_filename=None):
        # Enforce HITL: Only proceed if file is in Approved folder
        if draft_filename and not self.check_approval(draft_filename):
            print(f"HITL Error: {draft_filename} not found in Approved folder.")
            return False

        # Read content from file if provided
        if draft_filename:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            filepath = os.path.join(base_dir, "Approved", draft_filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                if "---" in content:
                    parts = content.split("---")
                    if len(parts) >= 3:
                        text = parts[2].strip()
                    else:
                        text = content
                else:
                    text = content

        if not text:
            print("Error: No tweet content provided.")
            return False

        if os.getenv("DRY_RUN") == "true":
            print(f"[DRY_RUN] Would post tweet: {text}")
            return True

        try:
            response = self.client.create_tweet(text=text, in_reply_to_tweet_id=reply_to_id)
            self._log_action(text, "success")
            return True
        except Exception as e:
            self._log_action(text, f"error: {str(e)}")
            return False

    def _log_action(self, text, result):
        log_file = f"Vault/Logs/twitter_{datetime.now().strftime('%Y-%m-%d')}.json"
        entry = {
            "timestamp": datetime.now().isoformat(),
            "text": text,
            "result": result
        }
        with open(log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
