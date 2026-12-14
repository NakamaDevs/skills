import 'package:flutter/widgets.dart';
import 'package:shad/shad.dart';

/// The brand colors of the app. This file is the only place that holds a
/// color value. Each color goes into one slot of a shad color scheme, so
/// every component follows it.
abstract final class Brand {
  static const ink = Color(0xff10163a);
  static const paper = Color(0xfffaf9f6);
  static const coral = Color(0xffff5a3c);
}

/// Colors that shad has no slot for. They change with the theme.
extension AppColors on ShadColorScheme {
  Color get highlight => custom['highlight']!;
}

/// The style gives the geometry: radius, spacing, and control height.
/// Change this one value to change the look of every component.
const _style = ShadStyleTokens.nova;

ShadThemeData lightTheme() => ShadThemeData(
  brightness: Brightness.light,
  style: _style,
  colorScheme: const ShadSlateColorScheme.light(
    background: Brand.paper,
    foreground: Brand.ink,
    primary: Brand.ink,
    primaryForeground: Brand.paper,
    custom: {'highlight': Brand.coral},
  ),
);

ShadThemeData darkTheme() => ShadThemeData(
  brightness: Brightness.dark,
  style: _style,
  colorScheme: const ShadSlateColorScheme.dark(
    primary: Brand.paper,
    primaryForeground: Brand.ink,
    custom: {'highlight': Brand.coral},
  ),
);
