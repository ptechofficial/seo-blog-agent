"""Quick auth runner — prompts for credentials (never hardcode them)."""
from wp_auth import authenticate

cid = input("Enter your Client ID: ").strip()
csecret = input("Enter your Client Secret: ").strip()

token = authenticate(client_id=cid, client_secret=csecret)

if token:
    print(f"\n[SUCCESS] Ready to create blog posts!")
    print(f"Token: {token[:20]}...")
else:
    print("\n[FAILED] Authentication did not complete.")
