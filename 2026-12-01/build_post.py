#!/usr/bin/env python3
import os, shutil
SLUG = "openclaw-hermes-nanobot-nanoclaw-personal-agents-compared"
REPO = "/workspace/redreamality.github.io"
B = os.path.dirname(os.path.abspath(__file__))
dirs = {"cn": "blog-cn", "en": "blog-en", "ja": "blog-ja"}
for lang, d in dirs.items():
    s = open(f"{B}/draft/{lang}.md").read().replace("{{SLUG}}", SLUG)
    for key, name in (("ARCH", "arch"), ("PROMPT", "prompt"), ("CRON", "cron")):
        s = s.replace("{{SVG_%s}}" % key, open(f"{B}/svg/{name}-{lang}.svg").read().strip())
    assert "{{" not in s, lang
    open(f"{REPO}/src/content/{d}/{SLUG}.md", "w").write(s)
os.makedirs(f"{REPO}/public/assets/{SLUG}", exist_ok=True)
for f in ("prompt-size", "nanobot-memory", "hermes-memory", "cron-delivery", "exec-defaults", "hermes-approval"):
    shutil.copy(f"{B}/shots/{f}.webp", f"{REPO}/public/assets/{SLUG}/{f}.webp")
print("written", SLUG)
