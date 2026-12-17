#!/usr/bin/env python3
import os, shutil, sys
SLUG = "cowagent-qwenpaw-zeroclaw-nanobot-wechat-feishu-deploy-cost"
REPO = sys.argv[1] if len(sys.argv) > 1 else "/workspace/redreamality.github.io"
B = os.path.dirname(os.path.abspath(__file__))
dirs = {"cn": "blog-cn", "en": "blog-en", "ja": "blog-ja"}
for lang, d in dirs.items():
    s = open(f"{B}/draft/{lang}.md").read().replace("{{SLUG}}", SLUG)
    for key, name in (("ILINK", "ilink"), ("COST", "cost")):
        s = s.replace("{{SVG_%s}}" % key, open(f"{B}/svg/{name}-{lang}.svg").read().strip())
    assert "{{" not in s, lang
    open(f"{REPO}/src/content/{d}/{SLUG}.md", "w").write(s)
os.makedirs(f"{REPO}/public/assets/{SLUG}", exist_ok=True)
for f in ("wechat-qr", "qwenpaw-deps", "zeroclaw-channels", "feishu-scan", "nanobot-050", "hermes-weixin"):
    shutil.copy(f"{B}/shots/{f}.webp", f"{REPO}/public/assets/{SLUG}/{f}.webp")
print("written", SLUG, "->", REPO)
