# The blog

Each post is a Markdown file here, `<slug>.<lang>.md`, and gets its own address:

- `blog/<slug>.en.md` → `https://novila.app/blog/<slug>/`
- `blog/<slug>.sv.md` → `https://novila.app/sv/blogg/<slug>/`

The slug is lowercase a–z, 0–9 and `-`, and is the address, so never change it once a post is out. A post may be in
one language only; with the same slug in both, the language link on the page goes to the translation. Each language
also has a list of its posts (`/blog/`, `/sv/blogg/`), newest first, and an RSS feed (`/blog/feed.xml`,
`/sv/blogg/feed.xml`).

A post starts with three lines, then `---`, then the text:

```markdown
title: The title of the post
date: 2026-12-12
description: One or two sentences, shown in the list, in search results and in the feed.
---
The text. ## and ### are headings; paragraphs, "- " lists, *emphasis*, **strong**, `code` and
[links](https://example.com) work as usual.

![What the picture shows](screens/today.webp)
```

The date orders the posts and goes into the feed and the structured data; it isn't shown on the pages.

A line that is only an image shows one of the app's screens (`screens/<name>.webp`, from `site/screens/`) or a file
put in `blog/images/`; a file named `iphone-*.webp` is a whole iPhone screen and is drawn in an iPhone's frame. The alt
text is required. The builder fails on anything it can't render, so a pull request's
build shows the mistake before it is published. A merge to `main` publishes the post.

Posts follow the app's voice: a friend, never guilt, never a diagnosis; general advice only, no medical claims.
