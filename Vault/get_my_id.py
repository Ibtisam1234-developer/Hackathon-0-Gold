import os
import httpx
from dotenv import load_dotenv

# Load credentials from Vault/.env
load_dotenv(dotenv_path=os.path.join("Vault", ".env"))
token = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not token:
    print("Error: LINKEDIN_ACCESS_TOKEN not found in .env")
    exit(1)

# LinkedIn 'me' endpoint
url = "https://api.linkedin.com/v2/me"
headers = {"Authorization": f"Bearer {token}", "X-Restli-Protocol-Version": "2.0.0"}

response = httpx.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    print(f"SUCCESS! Your internal ID is: {data.get('id')}")
else:
    print(f"Error: {response.status_code} - {response.text}")
