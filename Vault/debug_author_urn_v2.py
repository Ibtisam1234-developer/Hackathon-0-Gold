import os
import httpx
from dotenv import load_dotenv

# Load credentials from Vault/.env
load_dotenv(dotenv_path=os.path.join("Vault", ".env"))
token = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not token:
    print("Error: LINKEDIN_ACCESS_TOKEN not found in .env")
    exit(1)

# LinkedIn 'userinfo' endpoint (OIDC)
url = "https://api.linkedin.com/v2/userinfo"
headers = {"Authorization": f"Bearer {token}"}

response = httpx.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    print(f"SUCCESS! Your internal OIDC data is: {data}")
    # The 'sub' field in OIDC is usually the ID LinkedIn wants for author URNs
    print(f"Try updating your Vault/.env with: LINKEDIN_PERSON_ID={data.get('sub')}")
else:
    print(f"Error: {response.status_code} - {response.text}")
