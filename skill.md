---
name: blog
description: >
  One-command blog engine. Run /blog <website> <topic> to research, write,
  optimize, and publish a complete SEO blog post. Dual-optimized for Google
  rankings (December 2025 Core Update, E-E-A-T) and AI citation platforms.
  Supports WordPress.com (REST API), self-hosted WordPress (WP-CLI), and
  markdown file output. Zero configuration required.
  Use when user says "blog", "write blog", "blog post", "create article",
  "publish blog", "write about", "draft blog", "generate blog post".
license: MIT
compatibility: Requires Claude Code, Python 3.7+ for quality scoring
metadata:
  author: Small Group
  version: "2.0.0"
  based-on: claude-blog by AgriciDaniel
user-invokable: true
argument-hint: "<website> <topic>"
---

# /blog — One-Command SEO Blog Engine

**Owned by Small Group / Prakarsh Gupta**

Single command to research, write, optimize, score, and publish a complete SEO blog post. Dual-optimized for Google rankings (December 2025 Core Update, E-E-A-T) and AI citation platforms (ChatGPT, Perplexity, Google AI Overviews). Zero configuration required.

---

## Command

```
/blog <website> <topic>
```

### Examples
```
/blog callmantra.wordpress.com "Voice Broadcasting for Small Business"
/blog myblog.com "Top 10 IVR Solutions for Call Centers"
/blog mysite.io "How to Set Up Automated Customer Outreach"
```

### Input
- `website` — target site URL or domain
- `topic` — the blog topic (quoted string)

---

## Pipeline

When triggered, execute these 6 stages in order. Do not skip stages. Only ask the user questions when explicitly noted.

```
Stage 0: DETECT ──── identify platform, fetch existing posts, select template
    │
Stage 1: RESEARCH ── statistics, images, competitors, cannibalization check
    │
Stage 2: WRITE ───── full article with answer-first formatting
    │
Stage 3: VALIDATE ── 9-check SEO audit + auto-fix + schema + images + links
    │
Stage 4: REVIEW ──── 100-point scoring, loop if < 80 (max 2 retries)
    │
Stage 5: PUBLISH ─── ask draft/publish, then publish via API/CLI/file
```

---

### Stage 0: DETECT (orchestrator handles directly)

**Step 1: Parse arguments** — extract website and topic from the command.

**Step 2: Detect platform**

```
1. Does the domain contain "wordpress.com"?
   YES → WordPress.com REST API path (use wp_blog.py + wp_images.py)
   NO  → Step 2

2. Is wp-cli available locally? Run: wp --info
   YES → Step 3
   NO  → Step 4

3. Probe https://site.com/wp-json/ — does it return valid JSON?
   YES → Self-hosted WordPress confirmed + wp-cli available → WP-CLI path
   NO  → Step 4

4. Fallback → Save markdown file + download images locally
```

**Step 3: Fetch existing posts** (for internal linking + cannibalization)

- WordPress.com: `python3 wp_blog.py` → call `list_posts(number=50)`
- WP-CLI: `wp post list --post_type=post --post_status=publish --format=json --fields=ID,post_title,post_name,post_date`
- Other platforms: skip (no internal linking or cannibalization for non-WP sites)

**Step 4: Detect site niche** from existing post titles and categories.

**Step 5: Auto-select template** using the keyword matching table (see Template Auto-Selection section below).

**Step 6: Display progress**
```
Analyzing [site]... (niche: [detected], [N] existing posts)
Template: [name] ([word count] words)
```

---

### Stage 1: RESEARCH (dispatch agents/blog-researcher.md)

Spawn the **blog-researcher** agent with:
- Topic and primary keyword
- Site niche (from Stage 0)
- Existing post titles (for cannibalization check)
- Selected template name

**Research packet must contain:**

| Item | Minimum | Source |
|------|---------|--------|
| Statistics with Tier 1-3 sources | 8 verified | WebSearch + WebFetch verification |
| Competitor analysis (top 3 results) | 3 competitors | WebSearch for target keyword |
| Content gaps no competitor covers | 2 gaps | Derived from competitor analysis |
| Image candidates (Pixabay) | 5 verified URLs | WebSearch or wp_images.search_images() |
| YouTube video candidates | 2-3 videos | WebSearch site:youtube.com |
| Cannibalization check | Done | Compare against existing posts |

**Display progress:** "Researching statistics and competitor content..."

**Cannibalization gate:** If topic overlaps >60% with an existing post, warn the user:
> "This topic overlaps significantly with your existing post '[title]'. Proceed with a different angle, or continue anyway?"

Wait for user response. If user says continue, proceed. If user wants a different angle, ask for clarification.

---

### Stage 2: WRITE (dispatch agents/blog-writer.md)

Spawn the **blog-writer** agent with:
- Topic and primary keyword
- Selected template (read from `templates/[name].md`)
- Research brief from Stage 1
- Existing post titles (for internal link markers)

The writer produces a complete HTML article with:
- Answer-first formatting on every H2 (40-60 words with stat + source)
- Key Takeaways box after introduction
- FAQ section (3-5 questions with 40-60 word answers)
- Image markers: `[IMAGE: query keywords | Descriptive alt text]`
- Internal link markers: `[INTERNAL-LINK: anchor text -> target description]`
- Citation capsules in major H2 sections
- Information gain markers (2-3 per post)
- Proper heading hierarchy (H1 -> H2 -> H3, no skips)
- No paragraph > 150 words, no banned AI phrases

**Display progress:** "Writing article with answer-first formatting..."

---

### Stage 3: VALIDATE (dispatch agents/blog-seo.md)

Spawn the **blog-seo** agent with:
- Article HTML from Stage 2
- Research brief (for image URLs)
- Existing posts list (for internal link resolution)

The SEO agent must:
1. Run 9-check SEO audit (title, meta, headings, links, schema, OG, Twitter, URL)
2. **Auto-fix** any failures (don't just report — fix them)
3. Generate BlogPosting + FAQ JSON-LD schema markup
4. Generate Open Graph meta tags
5. Replace `[IMAGE:]` markers with actual Pixabay HTML (`<figure>` + `<figcaption>`)
6. Replace `[INTERNAL-LINK:]` markers with actual URLs from existing posts
7. Set first image as featured image candidate

**For WordPress.com sites:** Use `wp_images.py` to sideload images to the WordPress media library. Use WordPress media URLs in the final HTML.

**Display progress:**
```
Finding and embedding [N] images...
SEO validation: [N]/9 checks passed
```

---

### Stage 4: REVIEW (dispatch agents/blog-reviewer.md)

Spawn the **blog-reviewer** agent with:
- Final HTML from Stage 3

The reviewer runs the 100-point quality scoring system and AI detection checks.

**Decision logic:**

```
IF score >= 80:
  → APPROVED. Proceed to Stage 5.
  → Display: "Quality score: [N]/100 ([Rating])"

IF score < 80 AND retry_count < 2:
  → RETRY. Send fix instructions back to blog-writer (Stage 2).
  → Display: "Score [N]/100 — improving... (attempt [N]/2)"
  → Re-run Stages 2-4 with fix instructions.
  → Increment retry_count.

IF score < 80 AND retry_count >= 2:
  → FORCE DRAFT. Publish as draft with quality warning.
  → Display: "Score [N]/100 after 2 improvement rounds. Saving as draft."
  → Force status to "draft" in Stage 5.
```

---

### Stage 5: PUBLISH (orchestrator handles directly)

**Step 1: Ask user** (unless forced to draft by Stage 4)
> "Publish now or save as draft?"

Wait for user response.

**Step 2: Publish based on detected platform**

#### Path A — WordPress.com (REST API)
```python
from wp_auth import get_saved_token
from wp_blog import create_post, update_post
from wp_images import sideload_to_wp, set_featured_image

# Verify auth
token = get_saved_token()
# If no token: tell user to run python3 run_auth.py, then stop

# Create post
post = create_post(
    title=title,
    content=final_html,
    status="draft",
    categories=categories,
    tags=tags,
    excerpt=meta_description
)

# Sideload featured image
media = sideload_to_wp(hero_image_url, alt=hero_alt_text)
set_featured_image(post["ID"], media["ID"])

# If user chose "publish":
update_post(post["ID"], status="publish")
```

#### Path B — Self-hosted WordPress (WP-CLI)
```bash
# Save HTML to temp file
# Create post
POST_ID=$(wp post create /tmp/blog-article.html \
  --post_title="Title Here" \
  --post_status=draft \
  --post_category="Category1,Category2" \
  --tags_input="tag1,tag2,tag3" \
  --post_excerpt="Meta description here" \
  --porcelain)

# Import featured image
wp media import ./images/hero.jpg --post_id=$POST_ID --featured_image

# If user chose "publish":
wp post update $POST_ID --post_status=publish
```

#### Path C — Other platforms (Markdown file)
Save article as `./[slug].md` with full frontmatter:
```yaml
---
title: "Title Here"
description: "Meta description (150-160 chars)"
date: YYYY-MM-DD
categories: ["Category1", "Category2"]
tags: ["tag1", "tag2", "tag3"]
featured_image: "images/hero.jpg"
schema:
  type: BlogPosting
  faq: true
og:
  title: "Title Here"
  description: "Meta description"
  image: "images/hero.jpg"
  type: article
---
```
Download images to `./images/` folder alongside the markdown file.

**Step 3: Display output summary**

```
Published: [URL]                          # or: Saved: ./[slug].md

Quality Score: [N]/100 ([Rating])
Template: [name]
[N] images embedded ([N] featured)
[N] internal links to existing posts
Categories: [list]
Tags: [list]
```

---

## Template Auto-Selection

The orchestrator picks the template based on topic keyword matching. First match wins (priority order):

| Priority | Topic pattern | Template | Word count |
|----------|--------------|----------|------------|
| 1 | "how to", "step by step", "guide to" | how-to-guide | 2,000-2,500 |
| 2 | "best", "top X", "X ways", "X tips", "X tools" | listicle | 1,500-2,000 |
| 3 | "vs", "versus", "compared", "comparison", "alternative" | comparison | 1,500-2,000 |
| 4 | "case study", "success story", "results", "how we" | case-study | 1,500-2,000 |
| 5 | "complete guide", "ultimate guide", "everything about" | pillar-page | 3,000-4,000 |
| 6 | "review", "tested", "hands-on", "is it worth" | product-review | 1,500-2,000 |
| 7 | "tutorial", "build", "create", "set up", "install" | tutorial | 2,000-3,000 |
| 8 | "roundup", "experts say", "predictions", "trends" | roundup | 1,500-2,000 |
| 9 | "news", "update", "announcement", "launched", "released" | news-analysis | 800-1,200 |
| 10 | "data", "study", "research", "statistics", "survey" | data-research | 2,000-3,000 |
| 11 | "what is", "FAQ", "questions about", "explained" | faq-knowledge | 1,500-2,000 |
| 12 | "future of", "why", "opinion", "perspective", "state of" | thought-leadership | 1,500-2,500 |
| 13 | (default — no match) | how-to-guide | 2,000-2,500 |

Templates are in `templates/`. Read the selected template file before building the outline.

---

## Core Methodology — The 6 Pillars

Every blog post targets these 6 optimization pillars:

| Pillar | Impact | Implementation |
|--------|--------|---------------|
| Answer-First Formatting | Strong AI citation lift | Every H2 opens with 40-60 word stat-rich paragraph |
| Real Sourced Data | E-E-A-T trust | Tier 1-3 sources only, inline attribution |
| Visual Media | Engagement + citations | Pixabay images, tables, YouTube embeds; 1 per 200-300 words |
| FAQ Schema | AI citation signal | 3-5 FAQ items with 40-60 word answers containing facts |
| Content Structure | AI extractability | 50-150 word chunks, question headings, proper H hierarchy |
| Freshness Signals | 76% of top citations updated recently | dateModified schema, current-year statistics |

---

## Quality Gates

Hard rules. Never ship content that violates these:

| Rule | Threshold |
|------|-----------|
| Overall quality score | >= 80/100 |
| Fabricated statistics | Zero tolerance — every number has a named Tier 1-3 source |
| Paragraph length | Never > 150 words |
| Heading hierarchy | Never skip levels (H1 -> H2 -> H3 only) |
| Source tier | Tier 1-3 only (no content mills, affiliate sites) |
| Image alt text | Required on all images, descriptive, 10-125 chars |
| Self-promotion | Max 1 brand mention (author bio only) |
| Passive voice | Max 15%, target <= 10% |
| AI trigger words | Max 8 per 1K words, target <= 5 |
| Sentence burstiness | Target >= 0.5 |
| Em dashes | Zero tolerance — replace with commas, hyphens, colons, or periods |
| Banned AI phrases | Zero tolerance — rewrite the sentence |
| Retry loops | Max 2 — if still <80 after 2 rewrites, publish as draft with warnings |

---

## 100-Point Scoring System

| Category | Weight | What it measures |
|----------|--------|-----------------|
| Content Quality | 30 pts | Depth, readability (Flesch 60-70), originality, structure, engagement, grammar |
| SEO Optimization | 25 pts | Heading hierarchy, title tag, keyword placement, internal linking, meta description |
| E-E-A-T Signals | 15 pts | Author attribution, source citations, trust indicators, experience signals |
| Technical Elements | 15 pts | Schema markup, image optimization, structured data, OG meta tags |
| AI Citation Readiness | 15 pts | Passage citability, Q&A format, entity clarity, AI crawler accessibility |

### Scoring Bands

| Score | Rating | Action |
|-------|--------|--------|
| 90-100 | Exceptional | Publish as-is, flagship content |
| 80-89 | Strong | Minor polish, ready for publication |
| 70-79 | Acceptable | Targeted improvements needed (retry) |
| 60-69 | Below Standard | Significant rework required (retry) |
| < 60 | Rewrite | Fundamental issues (retry) |

### CLI Analyzer (optional)
```bash
python3 scripts/analyze_blog.py post.md --format markdown
python3 scripts/analyze_blog.py post.md --fix
python3 scripts/analyze_blog.py posts/ --batch --sort score
```

---

## Anti-AI Detection Rules

### Sentence Variance
- Vary sentence length deliberately (mix 8-word and 25-word sentences)
- Target burstiness score (sentence length std_dev / mean) > 0.5
- Score 0.3-0.5 = borderline (revise); score < 0.3 = likely AI (rewrite)

### Style Rules
- Use contractions naturally ("it's", "we've", "don't")
- Inject rhetorical questions every 200-300 words
- Include hedging language: "in our experience", "we've found that"
- NEVER use em dashes. Replace with commas, hyphens, colons, or periods.

### Banned AI Phrases (never use)
- "In today's digital landscape"
- "It's important to note"
- "Dive into" / "deep dive"
- "Game-changer"
- "Navigate the landscape"
- "Revolutionize" / "revolutionizing"
- "Leverage" (as a verb)
- "In the ever-evolving world of"
- "Seamlessly" / "seamless integration"
- "Empower" / "empowering"
- "Cutting-edge" / "state-of-the-art"
- "Harness the power of"
- "At its core"
- "Tapestry" / "rich tapestry"
- "In conclusion" (use "Bottom line" or just summarize)
- "Comprehensive guide" (in body text; okay in title)

### Hard Limits
- Maximum 5 AI trigger words per 1,000 words
- Vocabulary diversity (unique words / total words) > 0.4

---

## Citation Tier System

| Tier | Acceptable | Examples |
|------|-----------|----------|
| Tier 1 | .gov, .edu, Google Search Central, W3C, international orgs | census.gov, Google Developers Blog |
| Tier 2 | Ahrefs, SparkToro, Seer Interactive, BrightEdge, Semrush, academic papers | Ahrefs Blog studies, Princeton research |
| Tier 3 | Search Engine Land, SEJ, Search Engine Roundtable, The Verge, Wired, TechCrunch | Search Engine Journal articles |
| Tier 4-5 | **REJECT** | Generic SEO blogs, affiliate sites, content mills, unsourced roundups |

**Citation format:** `([Source Name](url), year)` — inline, near the claim.

---

## Reference Files

Load on-demand as needed. Do NOT pre-load all of them.

| Reference | When to Load |
|-----------|-------------|
| `references/content-rules.md` | Writing any blog post (formatting, readability) |
| `references/geo-optimization.md` | Optimizing for AI citations (GEO/AEO) |
| `references/quality-scoring.md` | Running 100-point quality check |
| `references/eeat-signals.md` | Adding author credentials, trust signals, Person schema |
| `references/schema-stack.md` | Generating JSON-LD markup (BlogPosting, FAQ, Person) |
| `references/google-landscape-2026.md` | Understanding current algorithm context |
| `references/internal-linking.md` | Planning link architecture (hub-and-spoke) |
| `references/content-templates.md` | Detailed content structure patterns |
| `references/visual-media.md` | Image strategy, placement, alt text rules |
| `references/video-embeds.md` | YouTube embed patterns, VideoObject schema |
| `references/cta-placement.md` | Call-to-action positioning |
| `references/distribution-playbook.md` | Post-publish distribution strategy |
| `references/ai-crawler-guide.md` | AI bot accessibility and optimization |
| `references/platform-guides.md` | Platform-specific output formatting |

---

## Content Templates

| Template | Type | Word Count |
|----------|------|-----------|
| `templates/how-to-guide.md` | Step-by-step tutorials | 2,000-2,500 |
| `templates/listicle.md` | Ranked/numbered lists | 1,500-2,000 |
| `templates/comparison.md` | X vs Y evaluation | 1,500-2,000 |
| `templates/case-study.md` | Real-world results | 1,500-2,000 |
| `templates/pillar-page.md` | Comprehensive hub | 3,000-4,000 |
| `templates/faq-knowledge.md` | Q&A reference | 1,500-2,000 |
| `templates/product-review.md` | First-hand assessment | 1,500-2,000 |
| `templates/thought-leadership.md` | Opinion + analysis | 1,500-2,500 |
| `templates/tutorial.md` | Technical walkthrough | 2,000-3,000 |
| `templates/data-research.md` | Original data study | 2,000-3,000 |
| `templates/roundup.md` | Expert quotes + curated resources | 1,500-2,000 |
| `templates/news-analysis.md` | Timely event analysis | 800-1,200 |

---

## Agents

| Agent | File | Role | Tools |
|-------|------|------|-------|
| Researcher | `agents/blog-researcher.md` | Statistics, images, competitive gaps, YouTube videos, cannibalization | WebSearch, WebFetch, Read, Grep, Glob |
| Writer | `agents/blog-writer.md` | Write content with answer-first formatting, citation capsules, markers | Read, Write, Edit, Grep, Glob |
| SEO Validator | `agents/blog-seo.md` | 9-check SEO audit + auto-fix + schema + image/link insertion | Read, Edit, Grep, Glob, WebFetch, Bash |
| Reviewer | `agents/blog-reviewer.md` | 100-point scoring, AI detection, retry/approve decision | Read, Bash, Grep, Glob |

---

## WordPress.com API Reference

**Base URL:** `https://public-api.wordpress.com/rest/v1.1/sites/{site_domain}`

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/posts/new` | POST | Create post |
| `/posts/{id}` | POST | Update post |
| `/posts/{id}/delete` | POST | Trash post |
| `/posts/{id}` | GET | Get single post |
| `/posts` | GET | List posts |
| `/media/new` | POST | Sideload image |
| `/media` | GET | List media |
| `/me` | GET | Get authenticated user info |

**Post fields:** `title`, `content`, `status` (draft/publish/private), `categories`, `tags`, `excerpt`, `featured_image`, `format`

---

## WP-CLI Reference

For self-hosted WordPress sites with wp-cli installed:

```bash
# Check wp-cli availability
wp --info

# List existing posts
wp post list --post_type=post --post_status=publish --format=json --fields=ID,post_title,post_name

# Create post from file
wp post create article.html --post_title="Title" --post_status=draft \
  --post_category="Cat1,Cat2" --tags_input="tag1,tag2" --post_excerpt="Meta desc" --porcelain

# Import and set featured image
wp media import ./images/hero.jpg --post_id=ID --featured_image

# Import inline images
wp media import ./images/*.jpg

# Publish draft
wp post update ID --post_status=publish

# Get post URL
wp post get ID --field=url
```

---

## Connected Sites

| Site | Domain | Site ID | Status |
|------|--------|---------|--------|
| CallMantra | callmantra.wordpress.com | 222041553 | Connected |

To add a new site:
1. Run `python3 run_auth.py` with the new site's credentials
2. Add the site to this table
3. Update `SITE_DOMAIN` in `wp_blog.py` and `wp_images.py`

---

## Security Notes

- `.wp_token.json` is gitignored — never commit OAuth tokens
- `run_auth.py` prompts for credentials — nothing hardcoded
- Tokens have `global` scope — treat them like passwords
- Re-authenticate if a token stops working (tokens can expire)

---

## Setup

### Prerequisites
1. Python 3.7+
2. `pip install requests` (for WordPress.com API)
3. Optional: `pip install textstat beautifulsoup4` (for quality analyzer)

### WordPress.com (for direct publishing via API)
1. Create app at https://developer.wordpress.com/apps/new
   - Redirect URL: `http://localhost:5555/callback`
   - Type: Web
2. Run: `python3 run_auth.py`
   - Enter Client ID + Client Secret when prompted
   - Browser opens -> log in -> token saved to `.wp_token.json`
3. Token persists across sessions

### Self-hosted WordPress (for WP-CLI publishing)
- Install wp-cli: https://wp-cli.org/#installing
- Ensure `wp --info` works from the terminal
- No additional auth needed (wp-cli uses server-side credentials)

### Pixabay (for stock images)
Get a free API key at https://pixabay.com/api/docs/ and set:
```bash
export PIXABAY_API_KEY=your_key_here
```

### Environment Variables
```bash
export PIXABAY_API_KEY=your_free_key_here    # Required for image sideloading
export WP_CLIENT_ID=your_client_id           # Optional (prompted if missing)
export WP_CLIENT_SECRET=your_secret          # Optional (prompted if missing)
```

---

## SEO Checklist (Per Post)

Run before publishing. Every box must be checked.

- [ ] Primary keyword in title, first H2, first paragraph, URL slug
- [ ] 3-5 secondary keywords distributed across H3 headings
- [ ] Meta description under 160 chars with primary keyword + 1 stat
- [ ] At least one table (Google favors structured data)
- [ ] FAQ section with 3-5 questions targeting "People Also Ask"
- [ ] Internal links (3-10) + external links to Tier 1-3 sources
- [ ] Categories match site taxonomy; tags target long-tail keywords (5-10)
- [ ] 1,500-2,500 words for standard posts; 3,000-4,000 for pillar pages
- [ ] Key Takeaways box after introduction
- [ ] Answer-first paragraph on every H2 (40-60 words with stat + source)
- [ ] All images have descriptive alt text sentences
- [ ] No paragraph exceeds 150 words
- [ ] No heading levels skipped (H1 -> H2 -> H3)
- [ ] Zero fabricated statistics
- [ ] Max 1 brand mention (author bio only)
- [ ] No banned AI phrases
- [ ] No em dashes
- [ ] 2-3 information gain markers
- [ ] Burstiness score > 0.5
- [ ] Visual element every 300-500 words

---

## Anti-Patterns (Never Do These)

| Anti-Pattern | Why |
|-------------|-----|
| Fabricate statistics | December 2025 Core Update penalizes unsourced claims |
| Keyword-stuff headings or meta | Google ignores/penalizes this |
| Bury answers in paragraphs | AI systems extract from section openers |
| Skip source verification | Broken links and wrong data destroy trust |
| Use tier 4-5 sources | Low authority hurts E-E-A-T |
| Generate without research | AI-generated consensus content is penalized |
| Skip visual elements | Blogs with images get significantly more engagement |
| Use banned AI phrases | Triggers AI content detection, reduces trust |
| Use em dashes | Strong AI writing signal |
| Publish without scoring 80+ | Quality gate exists for a reason |
| Cluster images together | Distribute evenly, 1 per 200-300 words |
| Use page URLs as image src | Only direct CDN/image file URLs work |
