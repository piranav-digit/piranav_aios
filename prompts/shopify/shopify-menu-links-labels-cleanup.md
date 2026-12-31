# Prompt — Shopify menu links & labels clean-up (any store)

**Created:** 2026-12-31 (first use: LED Sone FR, `jedsz8-km.myshopify.com`)
**Category:** shopify / navigation / implementation (approval-gated)

## Task
Clean up an existing store's navigation menus without changing structure: fix menu items whose link uses the internal `*.myshopify.com` address (or another hand-typed URL where a real resource exists), and fix label typos (lowercase first letter, leading/trailing spaces, wrong wording).

## Steps
1. **Read** all menus via Admin GraphQL: `menus(first:25){ nodes{ id handle title items{ id title type url resourceId items{...} } } }`.
2. **Verify on the live storefront** before claiming impact: fetch the homepage HTML, count `href="https://<shop>.myshopify.com/..."` links, and `curl -w "%{http_code} %{redirect_url}"` one of them. Shopify 301-redirects myshopify URLs to the primary domain — so the impact is an extra redirect + off-domain internal link, NOT a broken page. Do not overstate.
3. **Propose** a table (menu, item, now, new) in plain language. Separate "real customer-visible" fixes from "tidiness only". Wait for a yes.
4. **Look up IDs** — never guess: `collectionByHandle(handle:)` / page by handle for each relinked item.
5. **Apply** with `menuUpdate(id, title, handle, items:[...])` — the full item list of that menu with every existing item `id` kept, same order; change only `title`, or `type`+`resourceId` (HTTP → COLLECTION/PAGE). Keep `handle` unchanged (the theme references menus by handle).
6. **Verify**: re-read the menus (titles/types/resourceIds), re-fetch the live homepage (myshopify link count → 0, labels show).
7. Save evidence, validation, closure row.

## Constraints
- No structural change (no add/remove/reorder) unless separately approved.
- Menu handles stay the same.
- One menuUpdate per menu; if one fails, stop and report.
