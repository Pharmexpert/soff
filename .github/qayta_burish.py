"""Сайт jamlanma.uz'га кўчган. Кимдир эски саҳифаларни шу омборга қайта чиқарса, бу скрипт уларни яна янги манзилга буради.
Ишлатиш: python3 qayta_burish.py <omборнинг папкаси> <тузилма, масалан: soff=.  ёки  books=.,excel-shablonlar=excel-shablonlar>
Чиқарилган матн йўқолмайди: у git тарихида қолади. Google тасдиқ файли ва расмларга тегилмайди."""
import html, re, sys, urllib.error, urllib.request
from pathlib import Path

NEW = "https://jamlanma.uz"
root = Path(sys.argv[1]).resolve()
parts = dict(x.split("=") for x in sys.argv[2].split(","))
known = {}


def exists(url):
    """Янги сайтда шундай саҳифа борми. Сайт жавоб бермаса, бор деб ҳисобланади."""
    if url not in known:
        try:
            urllib.request.urlopen(urllib.request.Request(url, method="HEAD", headers={"User-Agent": "redirect-check"}), timeout=15)
            known[url] = True
        except urllib.error.HTTPError as e:
            known[url] = e.code != 404
        except OSError:
            known[url] = True
    return known[url]


fixed, missing = [], []
for slug, sub in parts.items():
    base = root / sub
    others = [(root / s).resolve() for s in parts.values() if s != sub and s != "."]
    for f in sorted(base.rglob("*.html")):
        rel = f.relative_to(base)
        if any(p.startswith(".") for p in rel.parts) or re.fullmatch(r"google[0-9a-f]+\.html", f.name) or any(o in f.resolve().parents for o in others):
            continue
        text = f.read_text(encoding="utf8", errors="replace")
        if re.search(r'http-equiv="refresh" content="0; url=' + re.escape(NEW) + "/", text) and len(text) < 3000:
            continue
        p = rel.as_posix()
        url = f"{NEW}/{slug}/" + ("" if p == "index.html" else p[:-10] if p.endswith("/index.html") else p)
        if not exists(url):
            missing.append(p); url = f"{NEW}/{slug}/"
        t = re.search(r"<title>(.*?)</title>", text, re.S)
        title = html.escape(html.unescape(t[1].strip())) if t else "Jamlanma"
        lang, say = ("en", "This page has moved to") if slug == "books" else ("uz", "Sahifa yangi manzilga ko'chdi:")
        u = html.escape(url, quote=True)
        f.write_text(f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title>\n<link rel="canonical" href="{u}">\n<meta http-equiv="refresh" content="0; url={u}">\n'
                     f'<meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body><p>{say} <a href="{u}">{u}</a></p></body></html>\n', encoding="utf8")
        fixed.append(p)
print(f"Qayta burildi: {len(fixed)}")
for p in fixed: print("  ", p)
if missing:
    print("Yangi saytda yo'q, bo'lim bosh sahifasiga burildi:")
    for p in missing: print("  ", p)
