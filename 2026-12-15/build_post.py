#!/usr/bin/env python3
import os, shutil, sys
SLUG = "openclaw-2026-12-11-compaction-checkpoint-cron-upgrade"
REPO = sys.argv[1] if len(sys.argv) > 1 else "/workspace/redreamality.github.io"
B = os.path.dirname(os.path.abspath(__file__))
SHOTS = ("compact-1211", "compact-fail", "upgrade", "doctor-fix", "rollback", "cron-deny", "prompt-size")
for lang, d in {"cn": "blog-cn", "en": "blog-en", "ja": "blog-ja"}.items():
    s = open(f"{B}/draft/{lang}.md").read().replace("{{SLUG}}", SLUG)
    for key, name in (("COMPACTION", "compaction"), ("UPGRADE", "upgrade")):
        s = s.replace("{{SVG_%s}}" % key, open(f"{B}/svg/{name}-{lang}.svg").read().strip())
    assert "{{" not in s, lang
    for f in SHOTS: assert f"/assets/{SLUG}/{f}.webp" in s, (lang, f)
    open(f"{REPO}/src/content/{d}/{SLUG}.md", "w").write(s)
os.makedirs(f"{REPO}/public/assets/{SLUG}", exist_ok=True)
for f in SHOTS:
    shutil.copy(f"{B}/shots/{f}.webp", f"{REPO}/public/assets/{SLUG}/{f}.webp")
print("written", SLUG, "->", REPO)
