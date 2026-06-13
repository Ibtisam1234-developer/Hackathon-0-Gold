import xmlrpc.client
import os

url = "http://localhost:8069"
db = "gold_tier" # Put the name from Web UI
username = "muhammadibtisamasim@gmail.com"
password = "ibtisam"

common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
try:
    uid = common.authenticate(db, username, password, {})
    if uid:
        print(f"✅ SUCCESS! UID is: {uid}")
    else:
        print("❌ FAILED: Authenticate returned no UID.")
except Exception as e:
    print(f"❌ FAILED: {e}")
