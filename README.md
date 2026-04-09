<p align="center">
  <img src="https://img.shields.io/badge/One_Command-SEO_Blog_Engine-blue?style=for-the-badge&logo=wordpress&logoColor=white" alt="SEO Blog Engine" />
  <br />
  <strong>Research. Write. Optimize. Publish. One command.</strong>
  <br /><br />
  <a href="https://www.youtube.com/@smallgrp"><img src="https://img.shields.io/badge/YouTube-@smallgrp-FF0000?style=flat-square&logo=youtube&logoColor=white" alt="YouTube" /></a>
  <a href="https://www.linkedin.com/in/prakarshgupta"><img src="https://img.shields.io/badge/LinkedIn-Prakarsh_Gupta-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/ptechofficial"><img src="https://img.shields.io/badge/GitHub-ptechofficial-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
  <br /><br />
  <em>Built by <a href="https://www.linkedin.com/in/prakarshgupta">Prakarsh Gupta</a> at <strong>Small Group</strong> - AI Automation Agency</em>
</p>

---

## What is this?

An AI-powered blog engine that runs inside [Claude Code](https://claude.ai/claude-code). Give it a website and a topic, and it handles the entire pipeline: deep research with real statistics, SEO-optimized writing, quality scoring, and direct publishing to WordPress.

**No templates to fill. No manual SEO checklists. One command, one blog post.**

> **See it in action:** [How to Use Voice Broadcasting for Small Business - A 2026 Step-by-Step Guide](https://callmantra.wordpress.com/2026/04/09/how-to-use-voice-broadcasting-for-small-business-a-2026-step-by-step-guide/) - written and published entirely with `/blog`

---

## Quick Start

```bash
/blog callmantra.wordpress.com "Voice Broadcasting for Small Business"
```

That's it. The engine takes over from here.

---

## How It Works

```
  /blog <website> <topic>
           |
           v
  +------------------+
  |  DETECT          |  Identify platform, fetch existing posts, pick template
  +------------------+
           |
           v
  +------------------+
  |  RESEARCH        |  8+ verified stats, competitor analysis, images, videos
  +------------------+
           |
           v
  +------------------+
  |  WRITE           |  Full article with answer-first formatting & FAQ schema
  +------------------+
           |
           v
  +------------------+
  |  VALIDATE        |  9-check SEO audit, auto-fix issues, embed images & links
  +------------------+
           |
           v
  +------------------+
  |  REVIEW          |  100-point quality scoring (must hit 80+ to publish)
  +------------------+
           |
           v
  +------------------+
  |  PUBLISH         |  Push to WordPress via API, or save as markdown
  +------------------+
```

---

## What Makes This Different

| Feature | What it does |
|---------|-------------|
| **4 Specialized AI Agents** | Researcher, Writer, SEO Validator, and Reviewer work as a pipeline, each with a distinct role |
| **Real Research, Not Filler** | Every statistic comes from Tier 1-3 sources (`.gov`, `.edu`, Ahrefs, Semrush). Zero fabricated data |
| **Answer-First Formatting** | Every H2 section opens with a 40-60 word answer paragraph, optimized for Google AI Overviews and featured snippets |
| **100-Point Quality Scoring** | Content, SEO, E-E-A-T, Technical, and AI Citation readiness, all scored. Below 80? It rewrites automatically |
| **Anti-AI Detection** | Natural sentence variance, banned phrase filtering, burstiness scoring. Reads like a human wrote it |
| **Auto-Publishing** | Direct WordPress.com API integration. Creates the post, sideloads images, sets featured image, publishes |
| **12 Content Templates** | Auto-selected based on your topic. How-to, listicle, comparison, case study, pillar page, and 7 more |
| **Cannibalization Check** | Compares against your existing posts. Warns you before writing duplicate content |
| **FAQ Schema** | Auto-generates 3-5 FAQ items with JSON-LD markup for rich search results |
| **Internal Linking** | Reads your existing posts and weaves in relevant internal links automatically |

---

## The 4 Agents

```
  RESEARCHER               WRITER                SEO VALIDATOR           REVIEWER
  +-----------+            +-----------+          +-----------+          +-----------+
  | Finds 8+  |            | Writes    |          | Runs 9    |          | Scores    |
  | verified  |  ------>>  | complete  |  ---->>  | SEO       |  ---->> | out of    |
  | stats,    |   hands    | article   |  hands   | checks,   |  hands  | 100 pts,  |
  | images,   |   off      | with FAQs |  off     | auto-fix, |  off    | retries   |
  | gaps      |   brief    | & schema  |  HTML    | images,   |  final  | if < 80   |
  +-----------+            +-----------+          | links     |         +-----------+
                                                  +-----------+
```

| Agent | What it does | Tools it uses |
|-------|-------------|---------------|
| **Researcher** | Gathers 8+ statistics from authoritative sources, finds stock images, analyzes top 3 competitors, identifies content gaps, finds YouTube videos | WebSearch, WebFetch |
| **Writer** | Produces a complete HTML article using the selected template with answer-first formatting, citation capsules, and proper heading hierarchy | Read, Write, Edit |
| **SEO Validator** | Runs 9-check SEO audit, auto-fixes failures, generates JSON-LD schema, embeds images from Pixabay, resolves internal links | Read, Edit, WebFetch, Bash |
| **Reviewer** | Scores content on a 100-point system across 5 categories. If score < 80, sends it back to the Writer with fix instructions (max 2 retries) | Read, Bash |

---

## Quality Scoring (100 Points)

Every post is scored before publishing. No exceptions.

```
  Content Quality       ██████████████████████████████  30 pts
  SEO Optimization      █████████████████████████       25 pts
  E-E-A-T Signals       ███████████████                 15 pts
  Technical Elements    ███████████████                 15 pts
  AI Citation Ready     ███████████████                 15 pts
                                                       --------
                                                       100 pts
```

| Score | Rating | What happens |
|-------|--------|-------------|
| 90-100 | Exceptional | Publishes as-is |
| 80-89 | Strong | Publishes with minor polish |
| 70-79 | Needs work | Auto-retries with fix instructions |
| < 70 | Rewrite | Auto-retries, saves as draft after 2 attempts |

---

## 12 Content Templates

The engine auto-selects the right template based on your topic:

| Template | Trigger keywords | Word count |
|----------|-----------------|-----------|
| How-To Guide | "how to", "step by step", "guide to" | 2,000-2,500 |
| Listicle | "best", "top X", "X ways", "X tips" | 1,500-2,000 |
| Comparison | "vs", "compared", "alternative" | 1,500-2,000 |
| Case Study | "case study", "results", "how we" | 1,500-2,000 |
| Pillar Page | "complete guide", "ultimate guide" | 3,000-4,000 |
| Product Review | "review", "tested", "is it worth" | 1,500-2,000 |
| Tutorial | "tutorial", "build", "set up" | 2,000-3,000 |
| Roundup | "experts say", "predictions", "trends" | 1,500-2,000 |
| News Analysis | "news", "update", "launched" | 800-1,200 |
| Data Research | "data", "study", "statistics" | 2,000-3,000 |
| FAQ Knowledge | "what is", "FAQ", "explained" | 1,500-2,000 |
| Thought Leadership | "future of", "opinion", "state of" | 1,500-2,500 |

---

## 14 Reference Guides

Deep knowledge the agents pull from on-demand:

| Guide | Purpose |
|-------|---------|
| Content Rules | Formatting, readability, paragraph limits |
| E-E-A-T Signals | Author credentials, trust signals, Person schema |
| Schema Stack | JSON-LD markup (BlogPosting, FAQ, Person) |
| Google Landscape 2026 | Current algorithm context and ranking factors |
| Quality Scoring | 100-point rubric details |
| Geo Optimization | AI citation optimization (GEO/AEO) |
| Internal Linking | Hub-and-spoke link architecture |
| Visual Media | Image strategy, alt text rules, placement |
| Video Embeds | YouTube embed patterns, VideoObject schema |
| CTA Placement | Call-to-action positioning |
| Distribution Playbook | Post-publish promotion strategy |
| AI Crawler Guide | AI bot accessibility optimization |
| Content Templates | Detailed structure patterns |
| Platform Guides | Platform-specific output formatting |

---

## Supported Platforms

| Platform | How it publishes | Auth needed |
|----------|-----------------|-------------|
| **WordPress.com** | REST API (fully automatic) | OAuth2 token (one-time setup) |
| **Self-hosted WordPress** | WP-CLI (fully automatic) | wp-cli installed on server |
| **Any other site** | Saves markdown + images locally | None |

---

## Setup

### 1. WordPress.com (recommended)

```bash
# One-time setup
# Create app at https://developer.wordpress.com/apps/new (Redirect URL: http://localhost:5555/callback)
python3 run_auth.py    # Opens browser -> log in -> token saved
```

### 2. Self-hosted WordPress

```bash
# Just need wp-cli installed
wp --info              # Verify it works
```

### 3. Pixabay (for stock images)

```bash
export PIXABAY_API_KEY=your_free_key    # Get one at pixabay.com/api/docs
```

### 4. Quality Analyzer (optional CLI tool)

```bash
pip install requests textstat beautifulsoup4
python3 scripts/analyze_blog.py post.md --format markdown
```

---

## Project Structure

```
seo-blog-skill/
|
|-- skill.md                    # The /blog command orchestrator
|-- wp_auth.py                  # OAuth2 authentication
|-- wp_blog.py                  # WordPress.com REST API (CRUD)
|-- wp_images.py                # Pixabay search + WordPress media sideload
|-- run_auth.py                 # Quick auth setup script
|
|-- agents/
|   |-- blog-researcher.md      # Stats, images, competitors, gaps
|   |-- blog-writer.md          # Content generation
|   |-- blog-seo.md             # SEO audit + auto-fix
|   |-- blog-reviewer.md        # 100-point scoring + retry logic
|
|-- templates/                  # 12 auto-selected content templates
|-- references/                 # 14 deep knowledge guides
|-- scripts/
    |-- analyze_blog.py         # CLI quality analyzer
```

---

## Quality Gates

These are hard rules. The engine enforces them automatically:

- Every statistic must have a named Tier 1-3 source (`.gov`, `.edu`, Ahrefs, Semrush, etc.)
- No paragraph exceeds 150 words
- No heading levels are skipped (H1 -> H2 -> H3 only)
- Zero banned AI phrases ("deep dive", "game-changer", "in today's digital landscape", etc.)
- Zero em dashes (strong AI writing signal)
- Sentence burstiness score > 0.5 (natural writing rhythm)
- Passive voice under 15%
- Max 1 brand mention per post
- Must score 80+ out of 100 to publish (otherwise auto-retries, then saves as draft)

---

## Examples

```bash
# How-to guide (auto-selects how-to template)
/blog callmantra.wordpress.com "How to Set Up Voice Broadcasting for Small Business"

# Listicle (auto-selects listicle template)
/blog myblog.com "Top 10 IVR Solutions for Call Centers in 2026"

# Comparison post (auto-selects comparison template)
/blog mysite.io "RingCentral vs Twilio: Which is Better for Business VoIP?"

# Pillar page (auto-selects pillar template, 3000-4000 words)
/blog myblog.com "The Complete Guide to Business Phone Systems"
```

---

## Credits

Core blog engine inspired by [claude-blog](https://github.com/AgriciDaniel/claude-blog) by AgriciDaniel. WordPress.com integration, 4-agent pipeline, quality scoring system, and skill design by [Small Group](https://www.youtube.com/@smallgrp).

---

<p align="center">
  <a href="https://www.youtube.com/@smallgrp"><img src="https://img.shields.io/badge/YouTube-@smallgrp-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube" /></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/prakarshgupta"><img src="https://img.shields.io/badge/LinkedIn-Prakarsh_Gupta-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  &nbsp;
  <a href="https://github.com/ptechofficial"><img src="https://img.shields.io/badge/GitHub-ptechofficial-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
</p>

<p align="center">
  <sub>Built with Claude Code by Small Group - AI Automation Agency, Noida, India</sub>
</p>
