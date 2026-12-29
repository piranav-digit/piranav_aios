"""Clean a Shopify blog article body that was pasted as a full HTML page.

Usage: python -I clean_article.py <live-page.html> <out-clean.html>
Prompt: prompts/seo/shopify-blog-article-html-cleanup.md
"""
import re, sys

src = open(sys.argv[1], encoding="utf-8").read()

# 1. Extract the article body (content between the articleBody div and the pasted </footer>)
start = src.index('itemprop="articleBody"')
start = src.index(">", start) + 1
end = src.index("</footer>", start) + len("</footer>")
body = src[start:end].strip()

before = {
    "meta": len(re.findall(r"<meta\b", body)),
    "canonical": len(re.findall(r'rel="canonical"', body)),
    "bis_size": len(re.findall(r"bis_size=", body)),
    "main/header/footer": len(re.findall(r"<(main|header|footer)\b", body)),
    "h1 tag": len(re.findall(r"<h1\b", body)),
    "links (a href)": len(re.findall(r"<a\s[^>]*href=", body)),
    "images": len(re.findall(r"<img\b", body)),
    "h2": len(re.findall(r"<h2\b", body)),
    "bytes": len(body.encode("utf-8")),
}

# 2. Remove browser-extension attributes (Bitdefender bis_size)
body = re.sub(r"\s+bis_size='[^']*'", "", body)
body = re.sub(r'\s+bis_size="[^"]*"', "", body)

# 3. Remove the leading <p> that holds meta/canonical/preconnect/font links
body = re.sub(r"^<p>\s*<meta charset.*?</p>\s*", "", body, flags=re.S)

# 4. Replace the global <style> with the scoped one
style = open(sys.argv[1].replace("live-page-before.html", "scoped.css"), encoding="utf-8").read()
body = re.sub(r"<style>.*?</style>", "<style>\n" + style.strip() + "\n</style>", body, count=1, flags=re.S)

# 5. Drop empty spacer paragraph left after the style
body = re.sub(r"</style>\s*<p>\s*(&nbsp;|\s)*</p>", "</style>", body)

# 6. Landmarks -> div/p (theme already provides main/header/footer)
body = body.replace('<header class="hero wrap">', '<div class="hero wrap">').replace("</header>", "</div>")
body = body.replace('<main class="wrap">', '<div class="wrap">').replace("</main>", "</div>")
body = re.sub(r'<footer class="wrap">(.*?)</footer>', r'<p class="lg-foot wrap">\1</p>', body, flags=re.S)

# 7. Wrap everything in the scope class
out = '<div class="lg-guide">\n' + body + "\n</div>\n"

after = {
    "meta": len(re.findall(r"<meta\b", out)),
    "canonical": len(re.findall(r'rel="canonical"', out)),
    "bis_size": len(re.findall(r"bis_size=", out)),
    "main/header/footer": len(re.findall(r"<(main|header|footer)\b", out)),
    "h1 tag": len(re.findall(r"<h1\b", out)),
    "links (a href)": len(re.findall(r"<a\s[^>]*href=", out)),
    "images": len(re.findall(r"<img\b", out)),
    "h2": len(re.findall(r"<h2\b", out)),
    "bytes": len(out.encode("utf-8")),
}

# CSS check: every selector line inside <style> must be scoped
css = re.search(r"<style>(.*?)</style>", out, re.S).group(1)
unscoped = [s.strip() for s in re.findall(r"(?:^|})\s*([^{}@/][^{}]*)\{", css) if not s.strip().startswith(".lg-guide") and not s.strip().startswith("@")]

open(sys.argv[2], "w", encoding="utf-8").write(out)
print(f"{'check':22} {'before':>8} {'after':>8}")
for k in before:
    print(f"{k:22} {before[k]:>8} {after[k]:>8}")
print("unscoped CSS selectors:", unscoped or "NONE")
