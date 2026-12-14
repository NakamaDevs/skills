import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shad/shad.dart';
import 'package:shad_template/main.dart';
import 'package:shad_template/src/theme.dart';

void main() {
  testWidgets('the brand colors reach the components through the theme', (
    tester,
  ) async {
    await tester.pumpWidget(const App());
    final theme = ShadTheme.of(tester.element(find.byType(SignUpPage)));
    expect(theme.colorScheme.primary, anyOf(Brand.ink, Brand.paper));
    expect(theme.colorScheme.highlight, Brand.coral);
    expect(find.byType(ShadCard), findsOneWidget);
    expect(find.text('Beta'), findsOneWidget);
  });

  testWidgets('a short name shows the error and no toast', (tester) async {
    await tester.pumpWidget(const App());
    await tester.enterText(find.byType(EditableText), 'A');
    await tester.tap(find.byKey(const ValueKey('submit')));
    await tester.pump();
    expect(find.text('Give a name of 2 letters or more.'), findsOneWidget);
    expect(find.textContaining('Welcome'), findsNothing);
  });

  testWidgets('a valid name shows the toast', (tester) async {
    await tester.pumpWidget(const App());
    await tester.enterText(find.byType(EditableText), 'Ada');
    await tester.tap(find.byKey(const ValueKey('submit')));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Welcome, Ada'), findsOneWidget);
    // Let the toast timers end, so the test leaves no pending timer.
    await tester.pumpAndSettle(const Duration(seconds: 6));
  });
}
