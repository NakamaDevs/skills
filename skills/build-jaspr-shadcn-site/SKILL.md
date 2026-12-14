---
name: build-jaspr-shadcn-site
description: Build, extend, or review a static website in Dart with Jaspr, shadcn_jaspr components, and the Tailwind CSS standalone CLI, with no JavaScript on the page and no Node. Use for a marketing site, a documentation site, or a landing page in a NakamaDevs Dart repository, for adding a shadcn component to such a site, for a missing style or an oversized stylesheet, and for changing the pin of the shadcn_jaspr fork.
---

# Build a Jaspr site with shadcn components

This is the approach of [`NakamaDevs/genkan`](https://github.com/NakamaDevs/genkan).
The Dart VM renders each page to an HTML file. The Tailwind CLI makes one
stylesheet. The page has no script.

Use it for pages that only show content. Do not use it for a component that
needs JavaScript, such as a dialog, a dropdown menu, or a sheet. Those need a
Jaspr client build, which this skill does not cover.

## Parts

| Part | Source | Pin |
| --- | --- | --- |
| Pages | `jaspr` from pub.dev | `0.23.5` |
| Components | [`NakamaDevs/shadcn_jaspr`](https://github.com/NakamaDevs/shadcn_jaspr), through Git | `255e7536a94f44f17e0197bf76b648e75bcca9dc` |
| Stylesheet | Tailwind CSS standalone CLI, through mise | `4.3.5` |
| Language | Dart SDK, through mise | `3.14.1` |

Read [references/versions.md](references/versions.md) before you change a
pin. It has the dates, the mise tool lines, and the fork rules.

## Start a site

1. Copy [assets/template](assets/template) into the repository. Rename the
   package in `pubspec.yaml` and in the imports.
2. Add the Dart and Tailwind tool lines from
   [references/versions.md](references/versions.md) to `mise.toml`. Run
   `mise install`.
3. Run `dart pub get`. Commit `pubspec.lock`.
4. Run `dart test`, then `dart run tool/build.dart`. The site is in
   `build/site`.
5. Serve `build/site` with a static file server to look at it.

The template has four tests. Keep them, and add one for each new page.

## Rules that make it work

1. **Render on the Dart VM.** Call `Jaspr.initializeApp()` one time, then
   `renderComponent(Document(...))`. Do not add `build_runner` or
   `jaspr_builder`.
2. **End the process.** The build command calls `exit(0)` after the build.
   Jaspr keeps the process alive without it.
3. **Name each Tailwind source.** The theme file starts with
   `@import "tailwindcss" source(none);`. `lib/build.dart` adds one
   `@source` line for `lib/` and one for each shadcn_jaspr file in
   `shadcnSources`. Find the package folder with
   `Isolate.resolvePackageUri`, not with a path into the pub cache.
4. **Add the file when you add a component.** A component without its file
   in `shadcnSources` renders with no style. The file names are those in
   `lib/src/components/` of the fork.
5. **Dark colors follow the system.** The theme uses
   `@custom-variant dark (@media (prefers-color-scheme: dark));`. A `.dark`
   class needs JavaScript, which the page does not have.
6. **A link button is an `<a>`.** `ShadButton` makes a `<button>`. Use the
   `LinkButton` of the template for a link.
7. **Change a component with `className`.** Add `!` after a class to win
   over a class of the component, as in `size-14!`.
8. **Use `RawText` only for HTML that the repository made.** Never give it
   text from a visitor.
9. **Keep the Jaspr override.** shadcn_jaspr 0.4.3 asks for `jaspr ^0.22.0`.
   `dependency_overrides` sets `jaspr: 0.23.5`. The tests render every
   component in use, so a break shows there.

## Content from Markdown

Genkan loads its pages from Markdown files with YAML metadata. A release
build fails while a file is a draft or a required part is missing. Read
[references/content-model.md](references/content-model.md) when the site
needs text that a person edits.

## Checks

Run the quality gate of the repository. Without one, run:

```sh
dart format --output=none --set-exit-if-changed lib test tool
dart analyze --fatal-infos
dart test
dart run tool/build.dart
```

Then open the built page in a browser. Check light and dark colors and a
phone width. A test does not prove how the page looks.

A warning about a missing `.client.dart` file is normal. The site has no
client script.
