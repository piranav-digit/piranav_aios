# Evidence — LEDSone UK blog: table-lamp article HTML cleanup

**Requirement ID:** SEO-BLOG-HTML-2026-12-29-001
**Date:** 2026-12-29
**URL:** https://ledsone.co.uk/blogs/new/how-to-choose-the-right-table-lamp-for-your-home
**Prompt:** `prompts/seo/shopify-blog-article-html-cleanup.md`
**Files:** `evidence/seo/ledsone-uk-blog-table-lamp-html-cleanup-2026-12-29/`
- `live-page-before.html`: live page as fetched 2026-12-29 (471,207 bytes)
- `clean_article.py`: the cleanup script
- `scoped.css`: the rewritten CSS, scoped under `.lg-guide`
- `article-clean.html`: **the output to paste into Shopify**

## How it was found
Piranav ran Screaming Frog SEO Spider 24.3 (free) on ledsone.co.uk. The Issues tab showed:
- Canonicals: Outside `<head>` (1)
- Canonicals: Non-Indexable Canonical (1)
- Meta Description: Outside `<head>` (2) and Multiple (2)

Claude fetched the page and checked it independently:

| Line | Location | Tag |
|---|---|---|
| 46 | `<head>` | `<link rel="canonical" href=".../how-to-choose-the-right-table-lamp-for-your-home">` (correct, self) |
| 50 | `<head>` | meta description "Learn what a table lamp is…" |
| 742 | `</head>` | |
| 2181 | inside `itemprop="articleBody"` | `<meta charset>`, viewport, a 2nd meta description, **`<link rel="canonical" href=".../table-lamps-uk-buying-guide">`** |

`curl https://ledsone.co.uk/blogs/new/table-lamps-uk-buying-guide` returned **HTTP 404**. So the second canonical points to a page that doesn't exist.

**Root cause:** the article was written as a standalone HTML page, with its own head tags and global CSS, and pasted into the Shopify editor's HTML view. The `bis_size` attributes come from the Bitdefender browser extension on the computer used for the paste. Piranav supplied the same article HTML in chat, and it matches the live body.

## Other problems in the pasted HTML (not flagged by Screaming Frog)
- Global CSS leaked into the whole theme page: `body{background;font-size:18px}`, `*{box-sizing}`, `img{display:block}`, `a{color}`, `h1{...}` (restyles the theme's article title), `footer{text-align:center;padding}` (restyles the theme footer), `table`, `details`, `summary`.
- The dark-mode `prefers-color-scheme` block turns the article dark inside a light theme.
- Nested `<main>`, `<header>` and `<footer>` landmarks inside the theme's own landmarks.
- 332 `bis_size` attributes, about 23 KB of junk.

## Result (script output)

| Check | Before | After |
|---|---|---|
| `<meta>` in body | 3 | 0 |
| `rel="canonical"` in body | 1 | 0 |
| `bis_size` attributes | 332 | 0 |
| `<main>/<header>/<footer>` | 3 | 0 |
| `<h1>` | 0 | 0 |
| Links (`a href`) | 73 | 73 |
| Images | 11 | 11 |
| H2 | 12 | 12 |
| Size | 56,458 B | 32,905 B (−42%) |
| Unscoped CSS selectors | many | NONE |
| `<div>` open/close | n/a | 64 / 64 balanced |

The copy, links, images, alt text, TOC anchors and FAQ are unchanged. The Google Fonts `<link>` became an `@import` inside the scoped style.

## Not done (needs Piranav)
- Paste `article-clean.html` into Shopify admin → Online Store → Blog posts → this article → `<>` Show HTML (replace everything) → Save.
- Set the meta description in the article's "Search engine listing" field if it isn't already set (the head one currently reads "Learn what a table lamp is… from £17.49.").
- Find the 2nd URL in Screaming Frog under "Meta Description: Multiple" and apply the same cleanup there.

## Session context
In the same session Claude explained how Screaming Frog works, ran a 25-page Python demo crawl of ledsone.de (scratchpad only, not saved as a report), and explained how to verify crawler findings (View Source, GSC URL Inspection, testing 4xx results in incognito).
