#!/usr/bin/env python3
"""Builds Novila's website (novila.app) into build/site, which pages.yml publishes with GitHub Pages.

The site has a home page, questions and answers, a blog, the privacy policy and the terms of use, in English (at the
root) and Swedish (under /sv). The home pages and the questions are written by hand in site/; the policy and the terms are made
from docs/privacy-policy.md and docs/terms-of-use.md, the only copy of each: the app links here instead of showing
them. The site is in Nordic light like the app, and every picture is the app itself: the fonts are copied from the
app, and the phones, the tablet, the foldable and the widget show its own screens, which tools/site/screens.py cuts
from its screenshot references into site/screens.

    python3 tools/site/build_site.py

Needs only the standard library. It understands the subset of Markdown the two documents use: ## and ### headings,
paragraphs, "- " lists, *emphasis*, **strong**, `code` and [links](https://...). Anything it cannot place fails the
build instead of reaching the page.

The blog is made from blog/<slug>.<lang>.md, one file per post and language; see blog/README.md. Every post gets its
own address (/blog/<slug>/, /sv/blogg/<slug>/), and each language has a list of its posts and an RSS feed.

The guides are made the same way from guides/<name>.<lang>.md; see guides/README.md. They answer what people search
for, so each language has its own slug (/guides/<slug>/, /sv/guider/<slug>/).
"""

import hashlib
import html
import json
import re
import shutil
import struct
import sys
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
OUT = ROOT / "build" / "site"
DOMAIN = "https://novila.app"

LICENSES = ROOT / "core" / "designsystem" / "src" / "main" / "assets" / "licenses"
ICON = ROOT / "brand" / "icon" / "play-icon.png"
BLOG = ROOT / "blog"
GUIDES = ROOT / "guides"
LANGUAGES = {
    "en": {
        "prefix": "",
        "doc_section": "English",
        "switch": "Svenska",
        "privacy": "Privacy policy",
        "terms": "Terms of use",
        "home": "Home",
        "faq": "FAQ",
        "faq_title": "Questions and answers",
        "contact": "Contact",
        "play": "Google Play",
        "footer": "General advice on training, sleep and food. Not a medical device. "
        "This site has no cookies and no analytics.",
        "skip": "Skip to content",
        "blog": "Blog",
        "blog_intro": "Notes from Novila: what is new in the app, and the thinking behind it.",
        "blog_empty": "No posts yet.",
        "all_posts": "All posts",
        "home_title": "Novila: sleep diary, workouts and food diary, no account",
        "guides": "Guides",
        "guides_title": "Guides to sleep, training and rest",
        "guides_intro": "Short answers to everyday questions about sleep, training and rest, with the studies behind "
        "them and a way to find out what is true for you.",
        "guides_teaser": "Good to know",
        "all_guides": "All guides",
        "more_guides": "More guides",
        "byline": "By Joel Denke, who makes Novila. General advice, not medical care.",
        "app_title": "Find out what works for you",
        "app_text": "Novila is a free health app for sleep, training and food. No account, no ads, and what you log "
        "stays on your phone.",
    },
    "sv": {
        "prefix": "sv/",
        "doc_section": "Svenska",
        "switch": "English",
        "privacy": "Integritetspolicy",
        "terms": "Användarvillkor",
        "home": "Start",
        "faq": "FAQ",
        "faq_title": "Frågor och svar",
        "contact": "Kontakt",
        "play": "Google Play",
        "footer": "Allmänna råd om träning, sömn och kost. Inte en medicinteknisk produkt. "
        "Den här sidan har inga kakor och inga analysverktyg.",
        "skip": "Hoppa till innehållet",
        "blog": "Blogg",
        "blog_intro": "Anteckningar från Novila: vad som är nytt i appen och tankarna bakom.",
        "blog_empty": "Inga inlägg än.",
        "all_posts": "Alla inlägg",
        "home_title": "Novila: hälsoapp för sömn, träning och kost utan konto",
        "guides": "Guider",
        "guides_title": "Guider om sömn, träning och vila",
        "guides_intro": "Korta svar på vardagsfrågor om sömn, träning och vila, med studierna bakom och ett sätt att ta "
        "reda på vad som gäller för dig.",
        "guides_teaser": "Bra att veta",
        "all_guides": "Alla guider",
        "more_guides": "Fler guider",
        "byline": "Av Joel Denke, som gör Novila. Allmänna råd, inte vård.",
        "app_title": "Ta reda på vad som fungerar för dig",
        "app_text": "Novila är en gratis hälsoapp för sömn, träning och kost. Inget konto, ingen reklam, och det du "
        "loggar stannar i telefonen.",
    },
}

# Each page and its path per language. The paths are public addresses (the privacy policy's is in Play Console),
# so never move one.
PAGES = {
    "home": {"en": "", "sv": "sv/"},
    "faq": {"en": "faq/", "sv": "sv/fragor/"},
    "privacy": {"en": "privacy/", "sv": "sv/integritet/"},
    "terms": {"en": "terms/", "sv": "sv/villkor/"},
    "blog": {"en": "blog/", "sv": "sv/blogg/"},
    "guides": {"en": "guides/", "sv": "sv/guider/"},
}

CONTACT = "novila@joeldenke.se"
PLAY = "https://play.google.com/store/apps/details?id=se.novila"
# Sweden's store page: the app is in most of Europe only, and an address without a country can end up in the US.
APP_STORE = {
    "en": "https://apps.apple.com/se/app/id6846831843?l=en-GB",
    "sv": "https://apps.apple.com/se/app/id6846831843",
}

AUTHOR = {"@type": "Person", "@id": "https://www.joeldenke.com/#joel", "name": "Joel Denke", "url": "https://www.joeldenke.com/"}
ORGANIZATION = {
    "@type": "Organization",
    "@id": f"{DOMAIN}/#organization",
    "name": "Novila",
    "url": f"{DOMAIN}/",
    "logo": f"{DOMAIN}/icon.png",
    "sameAs": [PLAY, APP_STORE["sv"], "https://www.producthunt.com/posts/novila"],
}

DOCUMENTS = {"privacy": ROOT / "docs" / "privacy-policy.md", "terms": ROOT / "docs" / "terms-of-use.md"}


def structured_data(data):
    """Structured data as a script element, for search engines. It says only what the page itself says."""
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{text}</script>'


def breadcrumbs(*steps):
    """The way to a page as BreadcrumbList, from (name, path) pairs."""
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": url(path)}
            for i, (name, path) in enumerate(steps, 1)
        ],
    }


def inline(text):
    """Escapes text and turns the inline Markdown the documents use into HTML."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", out)

    def link(match):
        label, url = match.group(1), html.unescape(match.group(2))
        if not url.startswith("https://"):
            sys.exit(f"Only https links are allowed on the site: {url}")
        return f'<a href="{html.escape(url)}">{label}</a>'

    out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, out)
    if re.search(r"[*`\[\]]", out):
        sys.exit(f"Markdown the site can't render: {text}")
    return out


def markdown_to_html(lines, headings=(("### ", "h2"),), image=None):
    """Renders Markdown lines. In a document section ### becomes <h2>, since the page title is the <h1>; a blog post
    passes its own headings, and an image function for lines that are only ![alt](file)."""
    blocks, paragraph, items = [], [], []

    def flush():
        if paragraph:
            blocks.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()
        if items:
            blocks.append("<ul>\n" + "\n".join(f"  <li>{inline(item)}</li>" for item in items) + "\n</ul>")
            items.clear()

    for raw in lines:
        line = raw.strip()
        if not line:
            flush()
        elif line.startswith("#"):
            flush()
            tag = next((tag for mark, tag in headings if line.startswith(mark)), None)
            if not tag:
                sys.exit(f"Unexpected heading: {line}")
            blocks.append(f"<{tag}>{inline(line.split(' ', 1)[1])}</{tag}>")
        elif image and IMAGE.fullmatch(line):
            flush()
            blocks.append(image(*IMAGE.fullmatch(line).groups()))
        elif line.startswith("- "):
            if paragraph:
                flush()
            items.append(line[2:])
        elif items and raw.startswith("  "):
            items[-1] += " " + line
        else:
            if items:
                flush()
            paragraph.append(line)
    flush()
    return "\n".join(blocks)


IMAGE = re.compile(r"!\[([^\]]+)\]\(([\w./-]+)\)")


def document_section(path, section):
    """The lines under "## <section>" in a document, up to the next "## " or "---"."""
    lines = path.read_text(encoding="utf-8").splitlines()
    try:
        start = lines.index(f"## {section}") + 1
    except ValueError:
        sys.exit(f"{path.relative_to(ROOT)} has no '## {section}' section")
    end = start
    while end < len(lines) and not lines[end].startswith("## ") and lines[end].strip() != "---":
        end += 1
    return lines[start:end]


# Files that change in place get their content's hash in the address (style.css?v=…), so a browser never pairs a
# new page with an old copy, or half of one, from its cache.
VERSIONED = re.compile(r'((?:src|href)="[^"]*?)(style\.css|icon\.png|screens/[\w-]+\.webp)"')


def versioned(match):
    source = ICON if match.group(2) == "icon.png" else SITE / match.group(2)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()[:10]
    return f'{match.group(1)}{match.group(2)}?v={digest}"'


def url(path):
    return f"{DOMAIN}/{path}"


def render(page, lang, title, description, body, paths=None, switch=None, head="", kind="website"):
    """Puts a page body in site/layout.html and writes it to its path. paths are the page's addresses per language
    (PAGES[page] unless given; a blog post may have only one), switch the language link when a translation is
    missing, head extra lines for <head>, kind the page's Open Graph type."""
    strings = LANGUAGES[lang]
    other = "sv" if lang == "en" else "en"
    paths = paths or PAGES[page]
    path = paths[lang]
    page_title = title if page == "home" else f"{title} – Novila"
    alternates = [f'<link rel="alternate" hreflang="{code}" href="{url(paths[code])}">' for code in paths]
    if "en" in paths:
        alternates.append(f'<link rel="alternate" hreflang="x-default" href="{url(paths["en"])}">')
    values = {
        "lang": lang,
        "title": html.escape(page_title),
        "description": html.escape(description),
        "canonical": url(path),
        "alternates": "\n  ".join(alternates),
        "head": head,
        "kind": kind,
        "share_title": html.escape(title),
        "share_image": f"{DOMAIN}/share/{lang}.png",
        "locale": {"en": "en_GB", "sv": "sv_SE"}[lang],
        "root": "../" * path.count("/"),
        "home": PAGES["home"][lang],
        "home_label": strings["home"],
        "blog": PAGES["blog"][lang],
        "blog_label": strings["blog"],
        "guides": PAGES["guides"][lang],
        "guides_label": strings["guides"],
        "switch": paths.get(other) or switch or PAGES[page][other],
        "switch_lang": other,
        "switch_label": strings["switch"],
        "privacy": PAGES["privacy"][lang],
        "privacy_label": strings["privacy"],
        "terms": PAGES["terms"][lang],
        "terms_label": strings["terms"],
        "faq": PAGES["faq"][lang],
        "faq_label": strings["faq"],
        "contact": CONTACT,
        "play_url": f"{PLAY}&amp;hl={lang}",
        "play_label": strings["play"],
        "app_store_url": APP_STORE[lang],
        "contact_label": strings["contact"],
        "footer": html.escape(strings["footer"]),
        "skip": strings["skip"],
        "page": page,
        "body": body,
    }
    layout = (SITE / "layout.html").read_text(encoding="utf-8")

    def value(match):
        key = match.group(1)
        if key not in values:
            sys.exit(f"layout.html uses an unknown value: {key}")
        return str(values[key])

    text = re.sub(r"\{\{(\w+)\}\}", value, layout)
    # Links in the layout are written from the root; make them relative so the site also works from a folder.
    text = text.replace('href="/', f'href="{values["root"]}').replace('src="/', f'src="{values["root"]}')
    text = VERSIONED.sub(versioned, text)
    target = OUT / path / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def handwritten(name, lang):
    """A page written by hand in site/: its description (from the first line's comment) and its body."""
    text = (SITE / f"{name}.{lang}.html").read_text(encoding="utf-8")
    match = re.match(r"<!--\s*description:\s*(.+?)\s*-->\n", text)
    if not match:
        sys.exit(f"site/{name}.{lang}.html must start with <!-- description: ... -->")
    return match.group(1), text[match.end():]


def home(lang, guides):
    strings = LANGUAGES[lang]
    description, body = handwritten("home", lang)
    if body.count(GUIDES_MARK) != 1:
        sys.exit(f"site/home.{lang}.html must have one {GUIDES_MARK}")
    links = "\n".join(f'        <li><a href="/{g["path"]}">{html.escape(g["title"])}</a></li>' for g in guides[:4])
    teaser = (
        '<section class="faq-teaser" aria-labelledby="guides-title">\n'
        f'      <h2 id="guides-title">{strings["guides_teaser"]}</h2>\n      <ul>\n{links}\n      </ul>\n'
        f'      <p><a class="faq-all" href="/{PAGES["guides"][lang]}">{strings["all_guides"]}</a></p>\n    </section>'
    )
    # No rating here: Google wants one for its app result, and it may only be one the page itself shows.
    data = {
        "@graph": [
            ORGANIZATION,
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/#website",
                "name": "Novila",
                "url": f"{DOMAIN}/",
                "inLanguage": list(LANGUAGES),
                "publisher": {"@id": ORGANIZATION["@id"]},
            },
            {
                "@type": "MobileApplication",
                "@id": f"{DOMAIN}/#app",
                "name": "Novila",
                "description": description,
                "url": url(PAGES["home"][lang]),
                "image": f"{DOMAIN}/icon.png",
                "applicationCategory": "HealthApplication",
                "operatingSystem": "Android 8.0+, iOS 26+",
                "inLanguage": list(LANGUAGES),
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": 0, "priceCurrency": "SEK"},
                "installUrl": [PLAY, APP_STORE[lang]],
                "author": AUTHOR,
                "publisher": {"@id": ORGANIZATION["@id"]},
            },
        ]
    }
    body = body.replace(GUIDES_MARK, teaser) + "\n" + structured_data(data)
    hero = '<link rel="preload" as="image" href="/screens/today-low.webp" fetchpriority="high">'
    render("home", lang, strings["home_title"], description, body, head=hero)


GUIDES_MARK = "<!-- guides -->"


FAQ_ITEM = re.compile(
    r'<section class="faq-item" id="[a-z0-9-]+">\s*<h3>(.+?)</h3>\s*<div class="faq-answer">(.+?)</div>\s*</section>',
    re.S,
)


def plain(fragment):
    """The text of an HTML fragment, for the structured data search engines read."""
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment))).strip().replace(" .", ".")


def faq(lang):
    """The questions and answers, with the same questions as FAQPage structured data, so nothing is said twice."""
    description, body = handwritten("faq", lang)
    items = FAQ_ITEM.findall(body)
    if len(items) != body.count('class="faq-item"'):
        sys.exit(f"site/faq.{lang}.html has a question the builder can't read; see FAQ_ITEM")
    data = {
        "@type": "FAQPage",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
            for q, a in items
        ],
    }
    render("faq", lang, LANGUAGES[lang]["faq_title"], description, body + "\n" + structured_data(data))


def document(page, lang):
    strings = LANGUAGES[lang]
    title = strings[page]
    body = markdown_to_html(document_section(DOCUMENTS[page], strings["doc_section"]))
    content = f'<article class="document">\n<h1>{html.escape(title)}</h1>\n{body}\n</article>'
    render(page, lang, title, f"Novila – {title}", content)


FRONT = re.compile(r"(title|date|description|slug|updated): *(.+)")


def articles(folder, page):
    """The posts in blog/ or the guides in guides/: {name: {lang: article}}, read from <name>.<lang>.md. A post's name
    is its slug; a guide says its own, one per language. Every article knows its path."""
    where = folder.name
    required = {"title", "date", "description"} | ({"slug"} if page == "guides" else set())
    found = {}
    for source in sorted(folder.glob("*.md")):
        match = re.fullmatch(r"([a-z0-9]+(?:-[a-z0-9]+)*)\.(en|sv)\.md", source.name)
        if not match:
            if source.name == "README.md":
                continue
            sys.exit(f"{where}/{source.name}: name it <name>.<en|sv>.md, name in a-z, 0-9 and -")
        name, lang = match.groups()
        lines = source.read_text(encoding="utf-8").splitlines()
        if "---" not in lines:
            sys.exit(f"{where}/{source.name} must start with title:, date: and description:, then a line ---")
        split = lines.index("---")
        fields = {}
        for line in lines[:split]:
            field = FRONT.fullmatch(line.strip())
            if not field:
                if line.strip():
                    sys.exit(f"{where}/{source.name}: unknown line before ---: {line}")
                continue
            fields[field.group(1)] = field.group(2).strip()
        missing = required - fields.keys()
        if missing:
            sys.exit(f"{where}/{source.name} is missing {', '.join(sorted(missing))}")
        slug = fields.get("slug", name)
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or (page == "blog" and slug != name):
            sys.exit(f"{where}/{source.name}: slug can't be {slug}")
        try:
            day = date.fromisoformat(fields["date"])
            updated = date.fromisoformat(fields.get("updated", fields["date"]))
        except ValueError:
            sys.exit(f"{where}/{source.name}: date and updated must be YYYY-MM-DD")
        found.setdefault(name, {})[lang] = {
            "path": f"{PAGES[page][lang]}{slug}/",
            "title": fields["title"],
            "description": fields["description"],
            "date": day,
            "updated": updated,
            "lines": lines[split + 1 :],
            "source": source,
        }
    return found


def newest_first(found, lang):
    entries = [t[lang] for t in found.values() if lang in t]
    return sorted(entries, key=lambda e: (e["date"], e["path"]), reverse=True)


def webp_size(source):
    """The width and height of a WebP, from its header, so the page keeps the picture's place while it loads."""
    head = source.read_bytes()[:30]
    kind = head[12:16]
    if head[:4] != b"RIFF" or head[8:12] != b"WEBP":
        sys.exit(f"Not a WebP picture: {source.relative_to(ROOT)}")
    if kind == b"VP8X":
        return 1 + int.from_bytes(head[24:27], "little"), 1 + int.from_bytes(head[27:30], "little")
    if kind == b"VP8L":
        bits = int.from_bytes(head[21:25], "little")
        return 1 + (bits & 0x3FFF), 1 + (bits >> 14 & 0x3FFF)
    width, height = struct.unpack("<HH", head[26:30])
    return width & 0x3FFF, height & 0x3FFF


def feed_link(lang):
    title = html.escape(f"{LANGUAGES[lang]['blog']} – Novila")
    href = f"/{PAGES['blog'][lang]}feed.xml"
    return f'<link rel="alternate" type="application/rss+xml" title="{title}" href="{href}">'


def blog_image(alt, name):
    """An image in a post: one of the app's screens (screens/today.webp) or a file in blog/images/."""
    if name.startswith("screens/"):
        source, src = SITE / name, f"/{name}"
    else:
        source, src = BLOG / "images" / name, f"/blog/images/{name}"
    if not source.is_file() or ".." in name:
        sys.exit(f"A post shows an image that isn't there: {name}")
    width, height = webp_size(source)
    img = f'<img src="{src}" alt="{html.escape(alt)}" width="{width}" height="{height}" loading="lazy">'
    if name.startswith("iphone-"):
        # A whole iPhone screen, recorded with its status bar and Dynamic Island: shown in an iPhone's frame.
        return f'<figure><div class="iphone">{img}</div></figure>'
    return f"<figure>{img}</figure>"


def article_data(entry, lang, page, kind):
    """An article and the way to it as structured data."""
    strings = LANGUAGES[lang]
    article = {
        "@type": kind,
        "headline": entry["title"],
        "description": entry["description"],
        "image": f"{DOMAIN}/share/{lang}.png",
        "datePublished": entry["date"].isoformat(),
        "dateModified": entry["updated"].isoformat(),
        "inLanguage": lang,
        "url": url(entry["path"]),
        "mainEntityOfPage": url(entry["path"]),
        "author": AUTHOR,
        "publisher": ORGANIZATION,
    }
    way = breadcrumbs(
        ("Novila", PAGES["home"][lang]), (strings[page], PAGES[page][lang]), (entry["title"], entry["path"])
    )
    return structured_data({"@graph": [article, way]})


def article_paths(translations):
    return {lang: translations[lang]["path"] for lang in LANGUAGES if lang in translations}


def post(entry, lang, translations):
    strings = LANGUAGES[lang]
    body = markdown_to_html(entry["lines"], headings=ARTICLE_HEADINGS, image=blog_image)
    content = (
        '<article class="document post">\n'
        f"<h1>{html.escape(entry['title'])}</h1>\n{body}\n"
        f'<p class="post-back"><a href="/{PAGES["blog"][lang]}">{strings["all_posts"]}</a></p>\n'
        f"</article>\n{article_data(entry, lang, 'blog', 'BlogPosting')}"
    )
    render("blog", lang, entry["title"], entry["description"], content, article_paths(translations),
           head=feed_link(lang), kind="article")


ARTICLE_HEADINGS = (("## ", "h2"), ("### ", "h3"))


def store_badges(lang):
    """The Google Play and App Store badges, as the home page draws them."""
    badges = re.findall(r'<a class="play" href="[^"]+".*?</a>', handwritten("home", lang)[1], re.S)
    stores = [b for b in badges if "play.google.com" in b or "apps.apple.com" in b]
    if len(stores) != 2:
        sys.exit(f"site/home.{lang}.html must have one Google Play and one App Store badge")
    return "\n".join(stores)


def guide(entry, lang, translations, entries):
    """A guide: the answer, the app it can be tried in and the other guides."""
    strings = LANGUAGES[lang]
    body = markdown_to_html(entry["lines"], headings=ARTICLE_HEADINGS, image=blog_image)
    others = "\n".join(
        f'  <li><a href="/{e["path"]}">{html.escape(e["title"])}</a></li>' for e in entries if e is not entry
    )
    content = (
        '<article class="document post">\n'
        f"<h1>{html.escape(entry['title'])}</h1>\n"
        f'<p class="byline">{strings["byline"]}</p>\n{body}\n'
        f'<aside class="guide-app">\n<h2>{strings["app_title"]}</h2>\n<p>{strings["app_text"]}</p>\n'
        f'<p class="badges">{store_badges(lang)}</p>\n</aside>\n'
        f'<h2>{strings["more_guides"]}</h2>\n<ul>\n{others}\n</ul>\n'
        f"</article>\n{article_data(entry, lang, 'guides', 'Article')}"
    )
    render("guides", lang, entry["title"], entry["description"], content, article_paths(translations), kind="article")


def article_list(entries):
    items = [
        '<li class="post-item">\n'
        f'  <h2><a href="/{entry["path"]}">{html.escape(entry["title"])}</a></h2>\n'
        f'  <p>{html.escape(entry["description"])}</p>\n'
        "</li>"
        for entry in entries
    ]
    return '<ul class="post-list">\n' + "\n".join(items) + "\n</ul>"


def guide_list(lang, entries):
    strings = LANGUAGES[lang]
    content = (
        f'<section class="document blog">\n<h1>{strings["guides_title"]}</h1>\n'
        f'<p class="blog-intro">{strings["guides_intro"]}</p>\n{article_list(entries)}\n</section>'
    )
    render("guides", lang, strings["guides_title"], strings["guides_intro"], content)


def blog(lang, entries):
    """The list of a language's posts, newest first, and its RSS feed."""
    strings = LANGUAGES[lang]
    listing = article_list(entries) if entries else f"<p>{strings['blog_empty']}</p>"
    content = (
        f'<section class="document blog">\n<h1>{strings["blog"]}</h1>\n'
        f'<p class="blog-intro">{strings["blog_intro"]}</p>\n{listing}\n</section>'
    )
    render("blog", lang, strings["blog"], strings["blog_intro"], content, head=feed_link(lang))

    rss_items = "\n".join(
        "    <item>\n"
        f"      <title>{html.escape(entry['title'])}</title>\n"
        f"      <link>{url(entry['path'])}</link>\n"
        f"      <guid>{url(entry['path'])}</guid>\n"
        f"      <pubDate>{rss_date(entry['date'])}</pubDate>\n"
        f"      <description>{html.escape(entry['description'])}</description>\n"
        "    </item>"
        for entry in entries
    )
    (OUT / PAGES["blog"][lang] / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n'
        f"    <title>{html.escape(strings['blog'])} – Novila</title>\n"
        f"    <link>{url(PAGES['blog'][lang])}</link>\n"
        f"    <description>{html.escape(strings['blog_intro'])}</description>\n"
        f"    <language>{lang}</language>\n"
        f"{rss_items}\n  </channel>\n</rss>\n",
        encoding="utf-8",
    )


def rss_date(day):
    return format_datetime(datetime(day.year, day.month, day.day, 8, tzinfo=timezone.utc))


# Addresses that moved: old path → new path. Each old one gets a small page that sends the visitor on, so a shared
# link keeps working.
REDIRECTS = {
    "blog/fran-mobilen/": "blog/develop-from-my-mobile/",
    "sv/blogg/fran-mobilen/": "sv/blogg/develop-from-my-mobile/",
}


def redirect(old, new):
    if not (OUT / new / "index.html").is_file():
        sys.exit(f"A redirect points to a page that isn't there: {new}")
    target = url(new)
    page = (
        '<!doctype html>\n<html>\n<head>\n  <meta charset="utf-8">\n  <title>Novila</title>\n'
        f'  <link rel="canonical" href="{target}">\n  <meta name="robots" content="noindex">\n'
        f'  <meta http-equiv="refresh" content="0; url={target}">\n</head>\n'
        f'<body><p><a href="{target}">{target}</a></p></body>\n</html>\n'
    )
    (OUT / old).mkdir(parents=True, exist_ok=True)
    (OUT / old / "index.html").write_text(page, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    guides = articles(GUIDES, "guides")
    for lang in LANGUAGES:
        entries = newest_first(guides, lang)
        home(lang, entries)
        guide_list(lang, entries)
        for translations in guides.values():
            if lang in translations:
                guide(translations[lang], lang, translations, entries)
        faq(lang)
        document("privacy", lang)
        document("terms", lang)
    found = articles(BLOG, "blog")
    for translations in found.values():
        for lang, entry in translations.items():
            post(entry, lang, translations)
    for lang in LANGUAGES:
        blog(lang, newest_first(found, lang))
    if (BLOG / "images").is_dir():
        shutil.copytree(BLOG / "images", OUT / "blog" / "images")

    shutil.copy(SITE / "style.css", OUT / "style.css")
    shutil.copy(ICON, OUT / "icon.png")
    # The app's fonts, made small for the web by tools/site/fonts.py.
    shutil.copytree(SITE / "fonts", OUT / "fonts")
    # The picture a shared link shows, one per language, made by tools/site/share_image.js.
    shutil.copytree(SITE / "share", OUT / "share")
    shutil.copy(LICENSES / "hanken_grotesk_ofl.txt", OUT / "fonts" / "OFL.txt")
    shutil.copy(LICENSES / "bricolage_grotesque_ofl.txt", OUT / "fonts" / "OFL-bricolage-grotesque.txt")
    # The app's own screens in the devices, made small by tools/site/screens.py from its screenshot references.
    shutil.copytree(SITE / "screens", OUT / "screens")

    # GitHub Pages serves it for every missing path, at any depth, so its links are written from the root.
    shutil.copy(SITE / "404.html", OUT / "404.html")
    for source, target in REDIRECTS.items():
        redirect(source, target)
    # Only articles say when they changed: they have a date of their own, and a wrong one is worse than none.
    pages = [f"<loc>{url(paths[lang])}</loc>" for paths in PAGES.values() for lang in paths]
    pages += [
        f"<loc>{url(entry['path'])}</loc><lastmod>{entry['updated'].isoformat()}</lastmod>"
        for translations in [*guides.values(), *found.values()]
        for entry in translations.values()
    ]
    if len(set(pages)) != len(pages):
        sys.exit("Two pages have the same address")
    sitemap = "\n".join(f"  <url>{page}</url>" for page in pages)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap}\n</urlset>\n",
        encoding="utf-8",
    )
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {sum(1 for _ in OUT.rglob('*.html'))} pages in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
