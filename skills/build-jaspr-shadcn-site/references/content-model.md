# Content from Markdown

Genkan keeps every text of the site in Markdown files. A person changes the
site without a change to Dart code. This file gives the model. The code is
in [`NakamaDevs/genkan`](https://github.com/NakamaDevs/genkan): `lib/src/loader.dart`,
`lib/src/content.dart`, and `docs/content.md`.

## Structure decides the kind

```text
content/
  index.md          the home page
  404.md            the page for an unknown address
  _services/        a part of the home page, one file for each item
  _team/            a part of the home page, one file for each person
  about.md          a page at /about/
  legal/privacy.md  a page at /legal/privacy/
```

A folder that starts with `_` is a part of a page. Every other `.md` file
is a page at its path. An unknown `_` folder stops the build.

## Metadata feeds the page

Each file starts with YAML metadata, then the Markdown text:

```markdown
---
title: About us
description: Who we are.
nav: About
order: 2
draft: true
---

The text of the page.
```

| Key | Use |
| --- | --- |
| `title` | The heading and the document title |
| `description` | The `description` meta tag |
| `nav` | The label in the menu. No key, no menu entry |
| `order` | The position in the menu or in the part |
| `draft` | `true` marks a text that is not ready |

Parse the metadata with `package:yaml` and the text with
`package:markdown`. Genkan pins `markdown: 7.3.1` and `yaml: 3.1.4`.

## Rules

- **Refuse an unknown key.** A wrong key stops the build with an error that
  names the file. A typing error does not become a silent default.
- **Check each address.** Accept only `https://` and `mailto:` in a link
  field. Check that a photo file exists.
- **Refuse two pages at one path.**
- **Keep a list of open items.** Each draft file and each missing required
  part is one open item.
- **Guard the release.** `tool/build.dart --release` fails while the list
  has an item, and it prints the list. A build without `--release` shows a
  banner on each page and sets `robots` to `noindex, nofollow`.
- **Treat Markdown as trusted input.** Markdown can hold HTML, and the page
  shows it through `RawText`. Only people who can change the repository
  write content.
- **Test with a synthetic fixture.** Keep a complete content tree with
  invented names under `test/fixtures/`. Do not put real personal data in
  a test.
