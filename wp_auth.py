"""
WordPress.com OAuth2 Authentication Flow
Starts a local server, opens browser for login, captures the access token.
"""

import http.server
import urllib.parse
import webbrowser
import json
import sys
import os
import requests

# ── Config ──────────────────────────────────────────────────────────
CLIENT_ID = os.environ.get("WP_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("WP_CLIENT_SECRET", "")
REDIRECT_URI = "http://localhost:5555/callback"
SITE_DOMAIN = "callmantra.wordpress.com"
TOKEN_FILE = os.path.join(os.path.dirname(__file__), ".wp_token.json")

# ── Local callback server ───────────────────────────────────────────
access_token = None


class OAuthCallbackHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        global access_token
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == "/callback":
            query = urllib.parse.parse_qs(parsed.query)
            code = query.get("code", [None])[0]

            if code:
                # Exchange authorization code for access token
                token_resp = requests.post(
                    "https://public-api.wordpress.com/oauth2/token",
                    data={
                        "client_id": CLIENT_ID,
                        "client_secret": CLIENT_SECRET,
                        "redirect_uri": REDIRECT_URI,
                        "code": code,
                        "grant_type": "authorization_code",
                    },
                )

                if token_resp.status_code == 200:
                    token_data = token_resp.json()
                    access_token = token_data.get("access_token")

                    # Save token to file
                    with open(TOKEN_FILE, "w") as f:
                        json.dump(token_data, f, indent=2)

                    self.send_response(200)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(b"""
                    <html><body style="font-family:sans-serif;text-align:center;padding:60px;">
                    <h1 style="color:green;">Login Successful!</h1>
                    <p>You can close this tab and return to the terminal.</p>
                    </body></html>
                    """)
                    print(f"\n[OK] Token saved to {TOKEN_FILE}")
                    print(f"[OK] Blog ID: {token_data.get('blog_id')}")
                    print(f"[OK] Token type: {token_data.get('token_type')}")
                else:
                    self.send_response(400)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    error_msg = token_resp.text
                    self.wfile.write(
                        f"<html><body><h1>Error</h1><pre>{error_msg}</pre></body></html>".encode()
                    )
                    print(f"\n[ERROR] Token exchange failed: {error_msg}")
            else:
                error = query.get("error", ["unknown"])[0]
                self.send_response(400)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(
                    f"<html><body><h1>Error: {error}</h1></body></html>".encode()
                )
                print(f"\n[ERROR] Authorization denied: {error}")
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass  # Suppress HTTP logs


def get_saved_token():
    """Load token from file if it exists."""
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "r") as f:
            data = json.load(f)
            return data.get("access_token")
    return None


def authenticate(client_id, client_secret):
    """Run the full OAuth flow."""
    global CLIENT_ID, CLIENT_SECRET
    CLIENT_ID = client_id
    CLIENT_SECRET = client_secret

    # Check for existing token
    existing = get_saved_token()
    if existing:
        # Verify it still works
        test = requests.get(
            "https://public-api.wordpress.com/rest/v1.1/me",
            headers={"Authorization": f"Bearer {existing}"},
        )
        if test.status_code == 200:
            user = test.json()
            print(f"[OK] Already authenticated as: {user.get('display_name')} ({user.get('username')})")
            return existing

    # Start OAuth flow
    auth_url = (
        f"https://public-api.wordpress.com/oauth2/authorize"
        f"?client_id={CLIENT_ID}"
        f"&redirect_uri={urllib.parse.quote(REDIRECT_URI)}"
        f"&response_type=code"
        f"&scope=global"
    )

    print("\n── WordPress.com OAuth Login ──")
    print(f"Opening browser for authentication...")
    print(f"If it doesn't open, visit:\n{auth_url}\n")

    webbrowser.open(auth_url)

    # Start local server to catch the callback
    server = http.server.HTTPServer(("localhost", 5555), OAuthCallbackHandler)
    print("Waiting for login callback on http://localhost:5555 ...")

    while access_token is None:
        server.handle_request()

    server.server_close()
    return access_token


if __name__ == "__main__":
    cid = input("Enter your Client ID: ").strip()
    csecret = input("Enter your Client Secret: ").strip()
    token = authenticate(cid, csecret)
    if token:
        print(f"\n[SUCCESS] Authentication complete. Token saved.")
    else:
        print(f"\n[FAILED] Could not authenticate.")
