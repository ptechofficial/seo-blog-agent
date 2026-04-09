# SEO Blog Skill

One command to research, write, optimize, and publish a complete SEO blog post.

## Usage

```
/blog <website> <topic>
```

### Examples

```
/blog callmantra.wordpress.com "Voice Broadcasting for Small Business"
/blog myblog.com "Top 10 IVR Solutions for Call Centers"
/blog mysite.io "How to Set Up Automated Customer Outreach"
```

## What It Does

1. **Detects** your platform (WordPress.com, self-hosted WordPress, or other)
2. **Researches** 8+ statistics from authoritative sources, finds images, analyzes competitors
3. **Writes** a complete article with answer-first formatting, FAQ schema, and proper structure
4. **Validates** SEO (title, meta, headings, links, schema, OG tags) and auto-fixes issues
5. **Scores** quality on a 100-point system — loops until 80+ or publishes as draft
6. **Publishes** directly via API/WP-CLI, or saves as a ready-to-use markdown file

## Supported Platforms

| Platform | How it publishes |
|----------|-----------------|
| WordPress.com | REST API (automatic) |
| Self-hosted WordPress | WP-CLI (automatic) |
| Everything else | Saves markdown file + images |

## Setup

### WordPress.com (for direct publishing)

1. Create an app at https://developer.wordpress.com/apps/new
   - Redirect URL: `http://localhost:5555/callback`
   - Type: Web
2. Run: `python3 run_auth.py`
3. Done — token saved automatically

### Self-hosted WordPress (WP-CLI)

- Install wp-cli: https://wp-cli.org/#installing
- Ensure `wp --info` works from the terminal
- No additional auth needed

### Pixabay (for images)

Get a free API key at https://pixabay.com/api/docs/ and set:
```bash
export PIXABAY_API_KEY=your_key_here
```

### Quality Analyzer (optional)

```bash
pip install requests textstat beautifulsoup4
```

## Features

- **12 content templates** auto-selected by topic (how-to, listicle, comparison, tutorial, etc.)
- **100-point quality scoring** across 5 categories (content, SEO, E-E-A-T, technical, AI citation)
- **9-check SEO validation** with auto-fix
- **Anti-AI detection** (avoids trigger phrases, targets natural burstiness)
- **FAQ schema** auto-generated (3-5 questions with stats)
- **Internal linking** auto-detected from existing site posts
- **Cannibalization check** warns if topic overlaps with existing content
- **Fact-checking** verifies every statistic against Tier 1-3 sources
- **Image embedding** from Pixabay with proper alt text, loading attributes, figure tags
- **3 publishing paths** (WordPress.com API, WP-CLI, markdown file)

## Directory Structure

```
seo-blog-skill/
  skill.md                  # /blog orchestrator — single-command entry point
  wp_auth.py                # OAuth2 authentication (WordPress.com)
  wp_blog.py                # WordPress.com REST API wrapper (CRUD)
  wp_images.py              # Pixabay search + WordPress media sideload
  run_auth.py               # Quick-run auth script

  agents/                   # 4 pipeline agents
    blog-researcher.md      # Stats, images, competitors, cannibalization, YouTube
    blog-writer.md          # Content generation with answer-first formatting
    blog-seo.md             # SEO audit + auto-fix + schema + image/link insertion
    blog-reviewer.md        # 100-point scoring + AI detection + retry logic

  references/               # 14 on-demand knowledge documents
  templates/                # 12 content structure templates
  scripts/
    analyze_blog.py         # 100-point quality analyzer (CLI)
```

## Quality Scoring (100 Points)

| Category | Weight |
|----------|--------|
| Content Quality | 30 pts |
| SEO Optimization | 25 pts |
| E-E-A-T Signals | 15 pts |
| Technical Elements | 15 pts |
| AI Citation Readiness | 15 pts |

Must score 80+ to publish. Max 2 retry loops if under 80.

## Credits

Core blog engine based on [claude-blog](https://github.com/AgriciDaniel/claude-blog) by AgriciDaniel.
WordPress.com integration and skill design by Small Group.
