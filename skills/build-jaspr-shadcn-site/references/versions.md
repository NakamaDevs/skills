# Versions, tools, and the fork

All facts in this file were checked on 2026-12-14.

## Pins

| Part | Pin | Released | Source |
| --- | --- | --- | --- |
| `jaspr` | `0.23.5` | The pin of `NakamaDevs/atode` | pub.dev |
| `shadcn_jaspr` | `0.4.3`, commit `255e7536a94f44f17e0197bf76b648e75bcca9dc` | 2026-03-23 | [`NakamaDevs/shadcn_jaspr`](https://github.com/NakamaDevs/shadcn_jaspr) |
| Tailwind CSS CLI | `4.3.5` | 2026-11-06 | `tailwindlabs/tailwindcss` releases |
| Dart SDK | `3.14.1` | The pin of `NakamaDevs/atode` | Google's Dart archive |
| `lints` | `6.1.0` | | pub.dev |
| `test` | `1.33.0` | | pub.dev |

The template in `assets/template` passed format, analysis, 4 tests, and a
build with these pins on macOS arm64. Genkan passes CI with them on Linux
x64.

## mise tool lines

```toml
[tools]
"http:dart[url=https://storage.googleapis.com/dart-archive/channels/stable/release/{{version}}/sdk/dartsdk-{{os()}}-{{arch()}}-release.zip,bin_path=dart-sdk/bin]" = "3.14.1"
"github:tailwindlabs/tailwindcss[bin=tailwindcss,asset_pattern=tailwindcss-{{os()}}-{{arch()}}]" = "4.3.5"
```

The Tailwind CLI is one binary. It needs no Node. Run the build through
`mise exec --` or a mise task, so `tailwindcss` is on the path.

`mise lock` did not resolve the checksum of the Dart archive on 2026-12-14.
Copy the Dart block from `mise.lock` of `NakamaDevs/genkan` when the
repository locks its tools.

## The fork

The owner asked for the fork on 2026-12-14. The purpose is to keep the
source under NakamaDevs control if the upstream repository goes away.

| Item | Value |
| --- | --- |
| Fork | <https://github.com/NakamaDevs/shadcn_jaspr> |
| Upstream | <https://github.com/AurelVU/shadcn_jaspr> |
| License | MIT |
| Local difference | None |
| Upstream activity | Last commit on 2026-03-23 |

The `lib/` folder of the pinned commit was the same as the `lib/` folder of
the pub.dev release 0.4.3.

Rules:

- Pin `ref` to a full commit SHA. Do not use a branch name or a tag.
- To change the pin, read the diff from the old commit to the new commit
  first. Then run the tests and the build.
- Record a local change to the fork in the fork and in the repository that
  uses it.
- Apply the supply-chain policy of Kaicho to every package. It has a 7-day
  quarantine for a new release.

## Build when GitHub is not available

A computer that built the site before has the commit in its pub cache:

```sh
dart pub get --offline
```

A computer without the cache can use a local clone of the fork. Add
`pubspec_overrides.yaml` to the repository root, and do not commit it:

```yaml
dependency_overrides:
  jaspr: 0.23.5
  shadcn_jaspr:
    path: ../shadcn_jaspr
```

This file replaces the `dependency_overrides` of `pubspec.yaml`, so it
repeats the `jaspr` line. Check that the clone is at the pinned commit.
Both routes passed the Genkan tests on 2026-12-14.

## Component list

The fork has 60 component files in `lib/src/components/`. The template uses
three: `avatar.dart`, `badge.dart`, and `card.dart`. Only these three are
proved in a page without JavaScript. Read the source of a component before
you use it, and check the rendered page in a browser.

## The theme file

`assets/template/styles/site.tw.css` follows
`web/styles/globals.tw.css` of shadcn_jaspr 0.4.3. The MIT license of that
package is in `third-party-license-shadcn-jaspr.txt` in this skill. Keep
the note at the top of the theme file when you copy it.
