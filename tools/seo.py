"""SEO + AI search tags for every public page of hannahorner.com.
Run after adding or rewriting a page:  python3 tools/seo.py
It rewrites the block between <!--seo--> and <!--/seo--> in each page's <head>, the sitemap and llms.txt."""
import json, re, html, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://hannahorner.com"
OG = SITE + "/images/og-home.jpg"
PERSON = {
  "@type": "Person", "@id": SITE + "/#hanna", "name": "Hanna Horner", "url": SITE + "/",
  "image": SITE + "/images/og-home.jpg",
  "jobTitle": "Clinical Hypnotherapist, NLP Master Practitioner and High Performance Coach",
  "description": "Swedish-born, Canada-based clinical hypnotherapist and high performance coach for women with fast brains and a business to run. Co-creator of the Money, Mind & Business Claude plugin and co-founder of the PRYMESTATE app.",
  "knowsAbout": ["Hypnotherapy", "NLP", "Human Design", "Sustainable high performance", "Perimenopause", "HYROX", "Claude AI for small business"],
  "sameAs": ["https://www.instagram.com/hannahorner", "https://www.youtube.com/@hannahorner", "https://prymestate.com", "https://moneymindandbusiness.com"],
}
# path: (type, extra)
PAGES = {
  "": ("home", {"desc": "Clinical hypnotherapist Hanna Horner. Get out of your own way: free hypnosis, a brain quiz, and the AI team she runs her business on."}),
  "design/": ("free", {"name": "What's your brain actually built for? Free Human Design quiz"}),
  "clarity/": ("free", {"name": "What do you actually want? Free questions and the Light The Line morning hypnosis"}),
  "custom-hypnosis/": ("product", {"name": "Custom hypnosis recording, made from your own words", "price": "197", "currency": "CAD"}),
  "vault/": ("free", {"name": "The Vault: ten free hypnosis recordings", "desc": "Ten free hypnosis recordings from clinical hypnotherapist Hanna Horner: wake up tuned into your goals, quiet the second guessing, keep going when the day goes sideways, put yourself first, reset at noon, want the big thing again, finish strong, hit send on the business stuff, close the day and sleep."}),
  "yourday/": ("free", {"name": "YOUR DAY: a free Claude skill that builds your day on one card", "desc": "A free Claude skill from Hanna Horner: every morning your Claude builds one page with your North Star, three wins and your whole day in order. For popcorn brains with a business."}),
  "fed/": ("free", {"name": "Claude Feeds You: a free Claude skill for meal plans and shopping"}),
  "outofmyway/": ("product", {"name": "OUT OF MY WAY", "price": "497", "currency": "CAD"}),
  "prymestate/": ("product", {"name": "PRYMESTATE app: hypnosis first, then training and macros", "desc": "PRYMESTATE is a training, food and hypnosis app for women who know what to do and are done not doing it. Daily hypnosis recordings from clinical hypnotherapist Hanna Horner, then strength, cardio, macros and an AI coach. $37 CAD a month.", "price": "37", "currency": "CAD"}),
  "gogetit/": ("service", {"name": "GO GET IT: 12 weeks one on one with Hanna Horner", "price": "3000", "currency": "CAD"}),
  "clear/": ("event", {"name": "CLEAR 2026: free live group hypnosis", "start": "2026-12-28T12:00:00-07:00", "end": "2026-12-28T13:00:00-07:00"}),
  "notebook/": ("blog", {}),
  "notebook/your-week-by-design/": ("post", {"date": "2026-12-04", "image": SITE + "/notebook/your-week-by-design/img/og.jpg"}),
  "notebook/built-between-dog-walks/": ("post", {"date": "2026-12-04", "image": SITE + "/images/og-made.jpg", "desc": "Happy dogs at 5 am, a walk without my phone, a Danish deli and a new vacuum. Meanwhile my Claude built my whole website. Here is the day."}),
  "notebook/road-to-vegas/": ("post", {"date": "2026-12-04"}),
  "notebook/belief-playbook-what-you-believe-shows-up/": ("post", {"date": "2026-11-16"}),
  "notebook/hypnosis-playbook-know-what-to-do-but-dont/": ("post", {"date": "2026-11-16"}),
  "notebook/the-brain/": ("post", {"date": "2026-12-03"}),
  "made-with-claude/": ("about", {"image": SITE + "/images/og-made.jpg"}),
  "shelves/": ("about", {"desc": "What clinical hypnotherapist Hanna Horner personally keeps on her shelves: daily basics, immune herbs and mushrooms, homeopathic first aid, training, sleep and gut. Not a recommendation, not medical advice."}),
}

def esc(s): return html.escape(s, quote=True)

def faq(src):
    out = []
    for q, a in re.findall(r"<details[^>]*><summary>(.*?)</summary>(.*?)</details>", src, re.S):
        a = re.sub(r"<[^>]+>", " ", a); a = re.sub(r"\s+", " ", html.unescape(a)).strip()
        q = re.sub(r"<[^>]+>", "", html.unescape(q)).strip()
        if q and a: out.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return out

def build(path, kind, x, src):
    url = SITE + "/" + path
    title = html.unescape(re.search(r"<title>(.*?)</title>", src, re.S).group(1)).strip()
    m = re.search(r'<meta name="description" content="([^"]*)"', src)
    desc = x.get("desc") or (html.unescape(m.group(1)) if m else title)
    img = x.get("image", OG)
    graph = [PERSON]
    if kind == "home":
        graph.append({"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Hanna Horner", "publisher": {"@id": PERSON["@id"]}})
    elif kind == "free":
        graph.append({"@type": "WebPage", "url": url, "name": x["name"], "description": desc, "isAccessibleForFree": True, "author": {"@id": PERSON["@id"]}})
    elif kind in ("product", "service"):
        graph.append({"@type": "Product" if kind == "product" else "Service", "name": x["name"], "description": desc, "url": url,
                      ("brand" if kind == "product" else "provider"): {"@id": PERSON["@id"]},
                      "offers": {"@type": "Offer", "price": x["price"], "priceCurrency": x["currency"], "url": url, "availability": "https://schema.org/InStock"}})
    elif kind == "event":
        graph.append({"@type": "Event", "name": x["name"], "description": desc, "startDate": x["start"], "endDate": x["end"],
                      "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
                      "location": {"@type": "VirtualLocation", "url": url}, "isAccessibleForFree": True, "image": img,
                      "organizer": {"@id": PERSON["@id"]}, "performer": {"@id": PERSON["@id"]},
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CAD", "url": url, "availability": "https://schema.org/InStock"}})
    elif kind == "blog":
        graph.append({"@type": "Blog", "url": url, "name": "The Notebook", "description": desc, "author": {"@id": PERSON["@id"]}})
    elif kind == "post":
        graph.append({"@type": "BlogPosting", "headline": title.split(" · ")[0], "description": desc, "url": url, "image": img,
                      "datePublished": x["date"], "dateModified": x["date"], "author": {"@id": PERSON["@id"]}, "publisher": {"@id": PERSON["@id"]}})
    elif kind == "about":
        graph.append({"@type": "AboutPage", "url": url, "name": title.split(" · ")[0], "description": desc, "author": {"@id": PERSON["@id"]}})
    f = faq(src)
    if f: graph.append({"@type": "FAQPage", "mainEntity": f})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    tags = [
      f'<link rel="canonical" href="{url}">',
      f'<meta property="og:type" content="{"article" if kind == "post" else "website"}">',
      f'<meta property="og:site_name" content="Hanna Horner">',
      f'<meta property="og:title" content="{esc(title)}">',
      f'<meta property="og:description" content="{esc(desc)}">',
      f'<meta property="og:url" content="{url}">',
      f'<meta property="og:image" content="{img}">',
      '<meta property="og:image:width" content="1200">',
      '<meta property="og:image:height" content="630">',
      f'<meta property="og:image:alt" content="{title.split(" · ")[0]}">',
      '<meta name="twitter:card" content="summary_large_image">',
      f'<meta name="twitter:title" content="{esc(title)}">',
      f'<meta name="twitter:description" content="{esc(desc)}">',
      f'<meta name="twitter:image" content="{img}">',
      f'<script type="application/ld+json">{ld}</script>',
    ]
    if not m:
        tags.insert(0, f'<meta name="description" content="{esc(desc)}">')
    return "<!--seo-->" + "\n".join(tags) + "<!--/seo-->"

today = datetime.date.today().isoformat()
for path, (kind, x) in PAGES.items():
    fn = os.path.join(ROOT, path, "index.html")
    src = open(fn, encoding="utf-8").read()
    src = re.sub(r"<!--seo-->.*?<!--/seo-->\n?", "", src, flags=re.S)
    block = build(path, kind, x, src)
    src = src.replace("</title>", "</title>\n" + block, 1)
    open(fn, "w", encoding="utf-8").write(src)

with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for path in PAGES: f.write(f"<url><loc>{SITE}/{path}</loc><lastmod>{today}</lastmod></url>\n")
    f.write("</urlset>\n")
print("ok", len(PAGES))
