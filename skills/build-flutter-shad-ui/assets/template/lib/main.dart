import 'package:flutter/widgets.dart';
import 'package:shad/shad.dart';

import 'src/theme.dart';

void main() => runApp(const App());

class App extends StatelessWidget {
  const App({super.key});

  @override
  Widget build(BuildContext context) => ShadApp(
    title: 'Example',
    theme: lightTheme(),
    darkTheme: darkTheme(),
    home: const SignUpPage(),
  );
}

/// One card with a form. It shows the parts that most screens need: the
/// theme, spacing in theme steps, a card, a badge, an avatar, a form field
/// with a check, two button kinds, an icon, and a toast.
class SignUpPage extends StatefulWidget {
  const SignUpPage({super.key});

  @override
  State<SignUpPage> createState() => _SignUpPageState();
}

class _SignUpPageState extends State<SignUpPage> {
  final _form = GlobalKey<ShadFormState>();

  void _submit() {
    if (!_form.currentState!.saveAndValidate()) return;
    final name = _form.currentState!.value['name'];
    ShadToaster.of(context).show(ShadToast(title: Text('Welcome, $name')));
  }

  @override
  Widget build(BuildContext context) {
    final theme = ShadTheme.of(context);
    return ColoredBox(
      color: theme.colorScheme.background,
      child: Center(
        child: ShadCard(
          width: 380,
          title: ShadRow(
            spacing: 3,
            children: [
              const ShadAvatar('', fallback: Text('ND')),
              const Expanded(
                child: Text('Join the team', overflow: TextOverflow.ellipsis),
              ),
              ShadBadge(
                backgroundColor: theme.colorScheme.highlight,
                child: const Text('Beta'),
              ),
            ],
          ),
          description: const Text('One field, checked before it is sent.'),
          footer: ShadRow(
            mainAxisAlignment: MainAxisAlignment.end,
            spacing: 2,
            children: [
              ShadButton.outline(
                onPressed: () => _form.currentState!.reset(),
                child: const Text('Clear'),
              ),
              ShadButton(
                key: const ValueKey('submit'),
                onPressed: _submit,
                leading: const Icon(LucideIcons.send, size: 16),
                child: const Text('Send'),
              ),
            ],
          ),
          child: ShadForm(
            key: _form,
            child: ShadInputFormField(
              id: 'name',
              label: const Text('Name'),
              placeholder: const Text('Your name'),
              validator: (value) => value.trim().length < 2
                  ? 'Give a name of 2 letters or more.'
                  : null,
            ),
          ),
        ),
      ),
    );
  }
}
