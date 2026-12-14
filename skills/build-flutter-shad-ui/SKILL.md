---
name: build-flutter-shad-ui
description: Build, theme, or review a Flutter app that uses the shad package, the Serverpod port of shadcn/ui, from the NakamaDevs fork. Use to add shad to a Flutter app, to set brand colors and a style through ShadThemeData, to build a screen from shad components and theme-step spacing, to write widget tests for such a screen, to mix shad with Material widgets, and to change the pin of the shad fork.
---

# Build a Flutter UI with shad

`shad` is a Flutter port of shadcn/ui from Serverpod. It has more than 40
components. It does not depend on Material or Cupertino.

This skill gives the NakamaDevs setup: the fork, the pin, the theme file,
and the tests. It does not copy the component documentation. For a
component, use the upstream skill `shad-overview` from the fork:

```sh
npx skills add https://github.com/NakamaDevs/shad/tree/f122003f3a4a4056f5cda2141f2eafbeb932c5b0 --skill shad-overview --agent universal --yes
```

The same files are in the package: `skills/shad-overview/` in the pub cache
folder of `shad`.

## Parts

| Part | Source | Pin |
| --- | --- | --- |
| Components | [`NakamaDevs/shad`](https://github.com/NakamaDevs/shad), through Git | `f122003f3a4a4056f5cda2141f2eafbeb932c5b0`, release `1.0.2` |
| Flutter | The pin of the repository | Tested with `3.50.2` |

Read [references/versions.md](references/versions.md) before you change a
pin. It has the dates, the quarantine findings, and the fork rules.

## Add shad to an app

1. Add the `shad` dependency from
   [assets/template/pubspec.yaml](assets/template/pubspec.yaml). Keep the
   full commit SHA in `ref`.
2. Run `flutter pub get` with the Flutter of the repository. Check each new
   package against the 7-day quarantine. See the reference file.
3. Copy [assets/template/lib/src/theme.dart](assets/template/lib/src/theme.dart).
   Set the brand colors and the style there.
4. Make `ShadApp` the root widget, with `theme` and `darkTheme`. See
   [assets/template/lib/main.dart](assets/template/lib/main.dart).
5. Copy [assets/template/test/widget_test.dart](assets/template/test/widget_test.dart)
   and change it for the first screen.

## Rules

1. **Import one file.** `import 'package:shad/shad.dart';` with
   `package:flutter/widgets.dart`. Do not import Material in a screen that
   only has shad widgets.
2. **One file holds the colors.** Put each brand color into a slot of a
   shad color scheme, such as `primary`. Put a color that has no slot in
   the `custom` map, and read it through an extension. A widget never has a
   color value of its own.
3. **Read the theme in a widget.** `ShadTheme.of(context)` gives
   `colorScheme`, `textTheme`, `radius`, and `style`.
4. **The style gives the geometry.** `ShadStyleTokens` has eight styles:
   `vega`, `nova`, `maia`, `lyra`, `mira`, `luma`, `sera`, and `rhea`.
   Change the one value in the theme file. Do not set a radius or a control
   height in a widget.
5. **Spacing is in theme steps.** `ShadRow`, `ShadColumn`, `ShadGap`, and
   `ShadPadding` take steps of the spacing scale, not pixels.
   `ShadPadding.symmetric(horizontal: 6, vertical: 4)` is `px-6 py-4` of
   shadcn. `ShadPadding` has no plain constructor.
6. **A form holds its values.** Give each `*FormField` an `id`. Call
   `saveAndValidate()` on the `ShadFormState`, then read `value`. Do not
   keep one controller for each field.
7. **Messages come from the app root.** `ShadToaster.of(context)` and
   `ShadSonner.of(context)` work below `ShadApp`.
8. **Use the new names.** `ShadAvatar` takes `fallback`. The `placeholder`
   argument is deprecated in 1.0.2, and the analyzer reports it.
9. **Material is optional.** To use a Material widget, import
   `package:shad/material.dart` and wrap the app:
   `builder: (context, child) => ShadMaterial(child: child!)`. On Flutter
   3.50.2 the analyzer reports `package:flutter/material.dart` in your own
   file as deprecated. This is an information message, and it fails a
   check that treats information messages as errors.

## Tests

Write a widget test for each screen. The template has three:

- the brand colors reach the components through the theme;
- a wrong value shows the error of the field;
- a correct value shows the toast.

A toast starts timers. End the test with
`await tester.pumpAndSettle(const Duration(seconds: 6));` so no timer stays
pending. Find a button by a `ValueKey`, not by its position.

## Checks

Run the quality gate of the repository. Without one, run:

```sh
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test
```

Then run the app and look at the screen in light and dark colors. A widget
test does not prove how the screen looks.
