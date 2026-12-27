# The guides

Each guide answers one question people type into a search engine. It is a Markdown file per language,
`<name>.<lang>.md`, written like a blog post (`blog/README.md`) with one more line:

```markdown
title: The question, in the words people search with
slug: the-address-in-that-language
date: 2026-12-27
updated: 2027-02-01
description: The answer in one or two sentences, at most about 155 characters. Search results show it.
---
```

- `guides/<name>.en.md` → `https://novila.app/guides/<slug>/`, `guides/<name>.sv.md` → `https://novila.app/sv/guider/<slug>/`
- The slug is the address: never change it once a guide is out. `updated` is optional; set it when the answer changes,
  not for a typo.
- The first paragraph answers the question. The rest says why, for whom it may differ and how to find out for yourself.
- **Every number has a study**, linked under *Sources* and listed in the app repository's `docs/research.md`. Say how
  small or narrow a study was when it matters.
- General advice only: no diagnosis, no treatment, no promise that Novila helps against anything. Say when it is time
  to talk to someone in health care. The voice is a friend's, never guilt.
- The builder adds who wrote it, the app with its store badges and links to the other guides.
