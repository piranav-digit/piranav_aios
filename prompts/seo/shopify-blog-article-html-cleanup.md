# Prompt — Shopify Blog Article HTML Cleanup (SEO-safe paste)

**Category:** seo / shopify content
**Created:** 2026-12-29
**Trigger example:** Screaming Frog reports "Canonicals: Outside <head>", "Canonicals: Non-Indexable Canonical", "Meta Description: Multiple / Outside <head>" on a blog article.

## Prompt

> A Shopify blog article on [STORE DOMAIN] was written as a standalone HTML page and pasted into the article editor's HTML view. Clean the article body so it is safe to paste back into Shopify.
>
> **Input:** the article URL (fetch the live page and extract the `itemprop="articleBody"` container) or the pasted article HTML.
>
> **Must do:**
> 1. Remove every document-level tag from the body: `<meta charset>`, `<meta name="viewport">`, `<meta name="description">`, `<link rel="canonical">`, `<link rel="preconnect">`. The theme already outputs the canonical and meta description in `<head>`. Set the meta description in Shopify's "Search engine listing" field instead.
> 2. Remove browser-extension junk attributes, e.g. `bis_size='{...}'` (Bitdefender), `data-gramm`, etc.
> 3. Scope ALL CSS under one wrapper class (e.g. `.lg-guide`). No bare `:root`, `body`, `*`, `h1`, `img`, `a`, `table`, `th`, `td`, `details`, `summary`, `footer` selectors, because they leak into the theme header, footer and article title.
> 4. Remove `prefers-color-scheme: dark` blocks (the theme stays light, so the article must too).
> 5. Do not output `<main>`, `<header>` or `<footer>` inside the article. The theme already has these landmarks, so use `<div>` / `<p>`.
> 6. No `<h1>` in the body. The theme renders the article title as H1. Sections start at H2.
> 7. Keep all copy, links, images, alt text, TOC anchors and the FAQ unchanged.
> 8. Move any Google Fonts `<link rel="stylesheet">` to an `@import` at the top of the scoped `<style>`.
>
> **Verify:** 0 `<meta`, 0 `rel="canonical"`, 0 `bis_size`, 0 `<main`/`<header`/`<footer`/`<h1` in the output; every CSS rule starts with the wrapper class (or is an `@import`/`@media`); link and image counts are unchanged from the input.
>
> **Output:** a clean HTML file ready to paste into Shopify admin → Blog posts → article → `<>` Show HTML, plus a before/after counts table.

## Reuse notes
- Script used first time: `evidence/seo/ledsone-uk-blog-table-lamp-html-cleanup-2026-12-29/clean_article.py` (input = saved live HTML, output = clean HTML).
- After pasting: re-crawl the URL in Screaming Frog (List mode) and confirm the canonical / meta description issues are gone.

## Extension — Collection descriptions (added 2026-12-29, SEO-COLL-DESC-2026-12-29-001)
The same cleanup applies to **collection descriptions** (Shopify admin → Products → Collections → Description → `<>` Show HTML). They render through the theme's collection heading section, inside `<body>`.
Extra checks for collection descriptions:
1. Remove any `<p>`/`<meta>` block that holds `<meta name="description">` or a canonical. View-source `name="description"` must return **1** (the theme's `<head>` tag only).
2. Remove global `<style>` rules (`body`, `h1`, `h2`, `p`, `a`, `img`); scope them under a wrapper class or delete them.
3. If the guide is pasted twice, keep one copy and merge the unique points (view-source count of the guide H2 = 1).
4. Every image gets an alt text that matches it. Do not copy one alt (e.g. "rope pendant light") onto every image.
5. Convert markdown `*word*` to `<em>word</em>`.
6. Internal links point to the relevant collection, not the homepage, and have no `target="_blank"`.
7. **Live check fallback:** if Shopify returns 429/403 to automated fetches, ask Piranav for view-source Ctrl+F counts instead of re-fetching.

## Screaming Frog note — 429 "Too Many Requests"
A 4xx list where every row is `429 Too Many Requests` is Shopify rate limiting, not broken pages. Wait 1–2 h. Set Configuration → Speed → Max Threads 1, Limit URL/s 1–2. Select all rows in the 4xx filter → right-click → Re-Spider. Only the URLs that still return 404 are real issues.
