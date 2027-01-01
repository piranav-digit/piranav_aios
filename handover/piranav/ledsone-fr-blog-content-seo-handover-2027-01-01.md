# Handover — LED Sone FR blog content fixes → SEO team (2027-01-01)

**From:** Piranav (theme/schema work done by Claude Code) · **To:** SEO team · **Store:** ledsone.fr
**Why handed over:** content changes, not theme code. Piranav decided the SEO team owns them.

## 1. Height conflict in the dining-table pendant article (priority)
URL: https://ledsone.fr/blogs/news/comment-choisir-la-suspension-parfaite-pour-votre-table-a-manger
SEO title: "Hauteur Suspension Table à Manger : La Règle | LEDSone"

Meta description (what Google shows): "…la règle idéale, **entre 60 et 80 cm**, selon votre table."
The article body gives different ranges:
| Sentence (start) | Range |
|---|---|
| "La règle générale : suspendez votre luminaire…" | 75–90 cm |
| "Une bonne règle est de suspendre…" | 75–90 cm |
| "La règle généralement admise… lustre…" | 76–91 cm (= 30–36 in) |
| "Placez le bas de la suspension…" | 70–90 cm |
| "…70-80 cm est la norme pour une ambiance intime" | 70–80 cm |
| "Pour les très grandes suspensions…" | 60–70 cm |

**Recommended fix**
- One main rule: **75–90 cm** from table top to the bottom of the fixture (standard 30–36 in guideline).
- Exceptions labelled as exceptions: high ceilings ≈ +7–8 cm per 30 cm above 2.40 m; very large fixtures slightly higher.
- Meta description to match, e.g. "À quelle hauteur suspendre un luminaire au-dessus d'une table à manger ? La règle : entre 75 et 90 cm au-dessus du plateau, selon la taille du luminaire."
- The article repeats the rule in several sections (looks like merged drafts) — keep one.
- Also set a proper **excerpt**: the BlogPosting schema `description` uses the excerpt (falls back to the first 160 characters of the content), so it currently starts "La table à manger est le cœur de nombreuses maisons…".

**Why:** customers see conflicting numbers; Google / AI answers (ChatGPT, AI Overviews) quote one clear figure and may pick the wrong one or skip the page.

## 2. Other blog content items from the same audit (for the SEO team's backlog)
- Blog title is "News" (English), no H1 on `/blogs/news` → French title + meta description.
- 2 empty blogs return 200: `/blogs/guide`, `/blogs/comment-choisir-la-suspension-parfaite-pour-votre-table-a-manger` → delete or redirect.
- Organization schema: `sameAs` empty + a generic uk.pinterest link, no logo → needs the real social URLs (theme settings → social media).

## Already done in the theme (no action needed)
BlogPosting JSON-LD with its own URL, dateModified, description fallback, publisher logo; Blog schema on the listing; BreadcrumbList on articles; duplicate microdata removed (commits 7f77b55, c55a1d6).
Source: `reports/ledsone-fr/ledsone-fr-schema-ai-search-audit-2027-01-01.md` §5.

## Current state
Nothing changed in the article. Verified live 2027-01-01.
