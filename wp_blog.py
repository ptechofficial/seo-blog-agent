"""
WordPress.com Blog Post Creator
Creates and manages blog posts via the WordPress.com REST API.
"""

import json
import os
import requests

SITE_DOMAIN = "callmantra.wordpress.com"
TOKEN_FILE = os.path.join(os.path.dirname(__file__), ".wp_token.json")
API_BASE = f"https://public-api.wordpress.com/rest/v1.1/sites/{SITE_DOMAIN}"


def get_token():
    """Load the saved access token."""
    with open(TOKEN_FILE, "r") as f:
        data = json.load(f)
        return data["access_token"]


def headers():
    return {"Authorization": f"Bearer {get_token()}"}


# ── API Functions ───────────────────────────────────────────────────

def get_me():
    """Get the authenticated user's info."""
    resp = requests.get(
        "https://public-api.wordpress.com/rest/v1.1/me",
        headers=headers(),
    )
    resp.raise_for_status()
    return resp.json()


def get_site_info():
    """Get site details."""
    resp = requests.get(f"{API_BASE}", headers=headers())
    resp.raise_for_status()
    return resp.json()


def list_posts(number=10, status="publish,draft"):
    """List recent posts."""
    resp = requests.get(
        f"{API_BASE}/posts",
        headers=headers(),
        params={"number": number, "status": status},
    )
    resp.raise_for_status()
    return resp.json()


def create_post(
    title,
    content,
    status="draft",
    categories=None,
    tags=None,
    excerpt=None,
    featured_image=None,
    format="standard",
):
    """
    Create a new blog post.

    Args:
        title: Post title
        content: Post content (HTML supported)
        status: 'draft', 'publish', or 'private'
        categories: List of category names (will be created if they don't exist)
        tags: List of tag names
        excerpt: Short description / meta description
        featured_image: URL of featured image
        format: 'standard', 'aside', 'image', 'video', 'quote', 'link', 'gallery', 'status', 'chat'
    """
    data = {
        "title": title,
        "content": content,
        "status": status,
        "format": format,
    }

    if categories:
        data["categories"] = ",".join(categories)
    if tags:
        data["tags"] = ",".join(tags)
    if excerpt:
        data["excerpt"] = excerpt
    if featured_image:
        data["featured_image"] = featured_image

    resp = requests.post(f"{API_BASE}/posts/new", headers=headers(), data=data)
    resp.raise_for_status()
    return resp.json()


def update_post(post_id, **kwargs):
    """Update an existing post. Pass any fields to update."""
    resp = requests.post(
        f"{API_BASE}/posts/{post_id}",
        headers=headers(),
        data=kwargs,
    )
    resp.raise_for_status()
    return resp.json()


def delete_post(post_id):
    """Trash a post."""
    resp = requests.post(
        f"{API_BASE}/posts/{post_id}/delete",
        headers=headers(),
    )
    resp.raise_for_status()
    return resp.json()


def get_post(post_id):
    """Get a single post by ID."""
    resp = requests.get(f"{API_BASE}/posts/{post_id}", headers=headers())
    resp.raise_for_status()
    return resp.json()


# ── Convenience ─────────────────────────────────────────────────────

def publish_blog(title, content, categories=None, tags=None, excerpt=None):
    """Create and immediately publish a blog post."""
    return create_post(
        title=title,
        content=content,
        status="publish",
        categories=categories,
        tags=tags,
        excerpt=excerpt,
    )


if __name__ == "__main__":
    # Quick test
    me = get_me()
    print(f"Logged in as: {me['display_name']} ({me['username']})")

    site = get_site_info()
    print(f"Site: {site['name']} — {site['URL']}")

    posts = list_posts(number=5)
    print(f"\nRecent posts ({posts['found']} total):")
    for p in posts.get("posts", []):
        print(f"  [{p['status']}] {p['title']} (ID: {p['ID']})")
