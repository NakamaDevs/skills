# Versions and the fork

All facts in this file were checked on 2026-12-14.

## Pins

| Part | Pin | Released | Source |
| --- | --- | --- | --- |
| `shad` | `1.0.2`, commit `f122003f3a4a4056f5cda2141f2eafbeb932c5b0` | 2026-10-30 | [`NakamaDevs/shad`](https://github.com/NakamaDevs/shad) |
| Flutter | `3.50.2` (Dart 3.14.2) | 2026-12-04 | The pin of `NakamaDevs/atode` `apps/desktop` |

`shad` 1.0.2 asks for Dart `>=3.11.0 <4.0.0` and Flutter `>=3.41.0`.

The template in `assets/template` passed format, analysis, and 3 widget
tests with these pins on macOS arm64. No other platform was tested.

## Quarantine findings

Kaicho has a 7-day quarantine for a new release. On 2026-12-14, a new
resolve of the template gave two packages inside it:

| Package | Resolved | Released | Older version that passed the tests |
| --- | --- | --- | --- |
| `slang` | `4.19.4` | 2026-12-12 | `4.19.3` (2026-12-01) |
| `two_dimensional_scrollables` | `0.5.8` | 2026-12-11 | `0.5.7` (2026-12-01) |

Hold a young package back with `dependency_overrides`, and remove the
override after the quarantine ends:

```yaml
dependency_overrides:
  slang: 4.19.3
  two_dimensional_scrollables: 0.5.7
```

These two rows go out of date. Check every package of `pubspec.lock`
against pub.dev each time the lock changes. The API
`https://pub.dev/api/packages/<name>/versions/<version>` gives the date in
`published`.

## The fork

The owner asked for the fork on 2026-12-14. The purpose is to keep the
source under NakamaDevs control if the upstream repository goes away.

| Item | Value |
| --- | --- |
| Fork | <https://github.com/NakamaDevs/shad> |
| Upstream | <https://github.com/serverpod/shad> |
| License | MIT |
| Local difference | None |
| Upstream history | `shad` is a fork of `nank1ro/flutter-shadcn-ui` (`shadcn_ui`) |

The `lib/` folder of the pinned commit was the same as the `lib/` folder of
the pub.dev release 1.0.2.

Rules:

- Pin `ref` to a full commit SHA. Do not use a branch name or a tag.
- To change the pin, read `CHANGELOG.md` and `MIGRATION.md` of the fork and
  the diff from the old commit to the new commit. Then run the tests.
- Record a local change to the fork in the fork and in the repository that
  uses it.

## Build when GitHub is not available

A computer that built the app before has the commit in its pub cache:

```sh
flutter pub get --offline
```

A computer without the cache can use a local clone of the fork. Add
`pubspec_overrides.yaml` to the app folder, and do not commit it:

```yaml
dependency_overrides:
  shad:
    path: ../shad
```

Check that the clone is at the pinned commit. This route passed the
template tests on 2026-12-14.

## Why shad and not shadcn_ui

The owner selected `shad` on 2026-12-14. Data from pub.dev on that date:

| Package | Version | Likes | Downloads in 30 days |
| --- | --- | --- | --- |
| `shad` | `1.0.2`, semantic versioning | 18 | 3,959 |
| `shadcn_ui` | `0.61.2`, 5 releases in November 2026 | 985 | 109,549 |

`shad` has a stable version number, eight styles, and no Material
dependency. It has much less use, so expect fewer answers to a problem.
The widget names are almost the same in the two packages. Do not copy an
example for `shadcn_ui` without a check against the `shad` source.
