"""
WordPress.com Image Helper - Small Group / Prakarsh Gupta
Search Pixabay for free stock images and sideload them into WordPress.com media library.

Usage:
    from wp_images import search_images, sideload_to_wp, set_featured_image, find_and_embed

    # Search Pixabay for images
    images = search_images("voice broadcasting business", per_page=5)

    # Sideload an image URL into WordPress.com media library
    media = sideload_to_wp("https://cdn.pixabay.com/photo/.../image.jpg", alt="Description")

    # Set a media item as the post's featured image
    set_featured_image(post_id=53, media_id=media["ID"])

    # All-in-one: search, sideload, and return HTML img tags for embedding
    html_images = find_and_embed("voice broadcasting", count=4)

Requires:
    - PIXABAY_API_KEY environment variable (get free key at https://pixabay.com/api/docs/)
    - WordPress.com OAuth token (from wp_auth.py)
"""

import json
import os
import requests

# ── Config ─────────────────────────────────────────────────────────

SITE_DOMAIN = "callmantra.wordpress.com"
TOKEN_FILE = os.path.join(os.path.dirname(__file__), ".wp_token.json")
API_BASE = f"https://public-api.wordpress.com/rest/v1.1/sites/{SITE_DOMAIN}"
PIXABAY_URL = "https://pixabay.com/api/"


def _wp_token():
    """Load WordPress.com OAuth token."""
    with open(TOKEN_FILE, "r") as f:
        return json.load(f)["access_token"]


def _wp_headers():
    return {"Authorization": f"Bearer {_wp_token()}"}


def _pixabay_key():
    """Get Pixabay API key from environment."""
    key = os.environ.get("PIXABAY_API_KEY", "")
    if not key:
        raise ValueError(
            "PIXABAY_API_KEY not set. Get a free key at https://pixabay.com/api/docs/\n"
            "Set it with: export PIXABAY_API_KEY=your_key_here"
        )
    return key


# ── Pixabay Search ─────────────────────────────────────────────────

def search_images(query, per_page=5, image_type="photo", orientation="horizontal",
                  min_width=1200, category=None, order="popular"):
    """
    Search Pixabay for free stock images.

    Args:
        query: Search terms (e.g., "voice broadcasting business")
        per_page: Number of results (3-200)
        image_type: "photo", "illustration", "vector", or "all"
        orientation: "horizontal", "vertical", or "all"
        min_width: Minimum image width in pixels
        category: Optional category filter (business, technology, health, etc.)
        order: "popular" or "latest"

    Returns:
        List of dicts with: id, url, preview, alt_stub, width, height, tags, source
    """
    params = {
        "key": _pixabay_key(),
        "q": query,
        "per_page": per_page,
        "image_type": image_type,
        "orientation": orientation,
        "min_width": min_width,
        "order": order,
        "safesearch": "true",
    }
    if category:
        params["category"] = category

    resp = requests.get(PIXABAY_URL, params=params)
    resp.raise_for_status()
    data = resp.json()

    results = []
    for hit in data.get("hits", []):
        results.append({
            "id": hit["id"],
            "url": hit["largeImageURL"],          # Full-size CDN URL (1280px wide)
            "web_url": hit["webformatURL"],        # Medium-size (640px)
            "preview": hit["previewURL"],          # Thumbnail (150px)
            "page_url": hit["pageURL"],            # Pixabay page
            "alt_stub": hit.get("tags", "image"),  # Comma-separated tags
            "width": hit["imageWidth"],
            "height": hit["imageHeight"],
            "tags": hit.get("tags", ""),
            "source": "Pixabay",
            "user": hit.get("user", ""),
        })

    return results


def verify_image_url(url):
    """
    Verify that an image URL resolves (HTTP 200).

    Returns:
        (bool, int) - (is_valid, status_code)
    """
    try:
        resp = requests.head(url, timeout=10, allow_redirects=True)
        return resp.status_code == 200, resp.status_code
    except requests.RequestException:
        return False, 0


# ── WordPress.com Media Sideload ───────────────────────────────────

def sideload_to_wp(image_url, title=None, alt=None, caption=None, description=None):
    """
    Sideload an image from a URL into the WordPress.com media library.

    Args:
        image_url: Direct image URL (must be publicly accessible)
        title: Image title (optional)
        alt: Alt text for the image (recommended for SEO)
        caption: Image caption (optional)
        description: Image description (optional)

    Returns:
        Dict with media details including ID, URL, and metadata
    """
    data = {"media_urls[]": image_url}

    # Build attrs if any metadata provided
    attrs = {}
    if title:
        attrs["title"] = title
    if alt:
        attrs["alt"] = alt
    if caption:
        attrs["caption"] = caption
    if description:
        attrs["description"] = description

    if attrs:
        data["attrs[0][title]"] = attrs.get("title", "")
        data["attrs[0][alt]"] = attrs.get("alt", "")
        if caption:
            data["attrs[0][caption]"] = caption
        if description:
            data["attrs[0][description]"] = description

    resp = requests.post(
        f"{API_BASE}/media/new",
        headers=_wp_headers(),
        data=data,
    )
    resp.raise_for_status()
    result = resp.json()

    media_list = result.get("media", [])
    if media_list:
        return media_list[0]

    errors = result.get("media_errors", [])
    if errors:
        raise RuntimeError(f"Media sideload failed: {errors}")

    return result


def set_featured_image(post_id, media_id):
    """
    Set a media item as the featured image for a post.

    Args:
        post_id: WordPress post ID
        media_id: WordPress media ID (from sideload_to_wp)

    Returns:
        Updated post data
    """
    resp = requests.post(
        f"{API_BASE}/posts/{post_id}",
        headers=_wp_headers(),
        data={"featured_image": media_id},
    )
    resp.raise_for_status()
    return resp.json()


def list_media(number=10, mime_type="image"):
    """List media items in the WordPress.com media library."""
    resp = requests.get(
        f"{API_BASE}/media",
        headers=_wp_headers(),
        params={"number": number, "mime_type": mime_type},
    )
    resp.raise_for_status()
    return resp.json()


# ── High-Level Helpers ─────────────────────────────────────────────

def find_and_embed(query, count=4, sideload=False, post_id=None):
    """
    All-in-one: search Pixabay, verify URLs, optionally sideload to WP,
    and return HTML img tags ready to embed in blog content.

    Args:
        query: Search terms
        count: Number of images to find (default 4)
        sideload: If True, upload images to WP media library
        post_id: If provided with sideload=True, set first image as featured

    Returns:
        List of dicts with: html, url, alt, wp_media_id (if sideloaded)
    """
    images = search_images(query, per_page=count + 2)  # Extra in case some fail
    results = []

    for img in images:
        if len(results) >= count:
            break

        # Verify the URL works
        is_valid, status = verify_image_url(img["url"])
        if not is_valid:
            continue

        # Generate proper alt text
        alt = f"{img['alt_stub'].split(',')[0].strip().title()} - {query.title()}"

        url = img["url"]
        wp_media_id = None

        # Sideload to WordPress if requested
        if sideload:
            try:
                media = sideload_to_wp(
                    image_url=url,
                    title=f"{query.title()} - {img['alt_stub'].split(',')[0].strip().title()}",
                    alt=alt,
                )
                url = media.get("URL", url)
                wp_media_id = media.get("ID")

                # Set first image as featured
                if post_id and len(results) == 0 and wp_media_id:
                    set_featured_image(post_id, wp_media_id)
            except Exception as e:
                print(f"  Sideload failed for {img['url']}: {e}")
                # Fall back to direct CDN URL

        html = f'<img src="{url}" alt="{alt}" width="{img["width"]}" height="{img["height"]}" loading="lazy">'

        results.append({
            "html": html,
            "url": url,
            "alt": alt,
            "width": img["width"],
            "height": img["height"],
            "source": img["source"],
            "page_url": img["page_url"],
            "wp_media_id": wp_media_id,
        })

    return results


def generate_image_html(images, style="inline"):
    """
    Generate HTML for embedding images in blog content.

    Args:
        images: List from find_and_embed()
        style: "inline" (img tags) or "figure" (figure + figcaption)

    Returns:
        List of HTML strings
    """
    html_list = []
    for img in images:
        if style == "figure":
            html = (
                f'<figure>\n'
                f'  <img src="{img["url"]}" alt="{img["alt"]}" '
                f'width="{img["width"]}" height="{img["height"]}" loading="lazy">\n'
                f'  <figcaption>{img["alt"]}</figcaption>\n'
                f'</figure>'
            )
        else:
            html = img["html"]
        html_list.append(html)
    return html_list


# ── CLI ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python3 wp_images.py <search_query> [count]")
        print("       python3 wp_images.py 'voice broadcasting business' 5")
        print("\nRequires: PIXABAY_API_KEY environment variable")
        print("Get free key: https://pixabay.com/api/docs/")
        sys.exit(1)

    query = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 5

    print(f"Searching Pixabay for: '{query}' (top {count})\n")

    try:
        images = search_images(query, per_page=count)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    if not images:
        print("No images found.")
        sys.exit(0)

    for i, img in enumerate(images, 1):
        valid, status = verify_image_url(img["url"])
        status_icon = "OK" if valid else f"FAIL ({status})"
        print(f"{i}. [{status_icon}] {img['tags']}")
        print(f"   URL: {img['url']}")
        print(f"   Size: {img['width']}x{img['height']}")
        print(f"   Page: {img['page_url']}")
        print()
