import 'package:jaspr/dom.dart';
import 'package:jaspr/server.dart';
import 'package:shadcn_jaspr/shadcn_jaspr.dart';

Component _t(String value) => Component.text(value);

/// One person on the page. Real sites load this from content files.
class Person {
  const Person({required this.name, required this.role, this.photo});

  final String name;
  final String role;

  /// The address of the portrait, or null to show the initials.
  final String? photo;

  String get initials => name
      .split(' ')
      .where((part) => part.isNotEmpty)
      .map((part) => part[0])
      .take(2)
      .join()
      .toUpperCase();
}

/// One HTML document: the head and [children]. The page needs no
/// JavaScript, so it uses only components that work without it.
class Shell extends StatelessComponent {
  const Shell({required this.title, required this.children, super.key});

  final String title;
  final List<Component> children;

  @override
  Component build(BuildContext context) => Document(
    title: title,
    lang: 'en',
    meta: const {'color-scheme': 'light dark'},
    head: [link(rel: 'stylesheet', href: 'styles.css')],
    body: main_(classes: 'mx-auto w-full max-w-3xl px-6 py-16', children),
  );
}

/// The home page: a heading, a link button, and one card for each person.
class HomePage extends StatelessComponent {
  const HomePage(this.people, {super.key});

  final List<Person> people;

  @override
  Component build(BuildContext context) => Shell(
    title: 'Example',
    children: [
      ShadBadge(variant: BadgeVariant.outline, [_t('Static HTML')]),
      h1(classes: 'mt-4 text-4xl font-extrabold tracking-tight', [
        _t('The team'),
      ]),
      div(classes: 'mt-6', [
        const LinkButton('Write to us', href: 'mailto:hello@site.example'),
      ]),
      ul(classes: 'mt-10 grid gap-6 sm:grid-cols-2', [
        for (final person in people) li([PersonCard(person)]),
      ]),
    ],
  );
}

class PersonCard extends StatelessComponent {
  const PersonCard(this.person, {super.key});

  final Person person;

  @override
  Component build(BuildContext context) => ShadCard(className: 'h-full', [
    ShadCardContent(className: 'flex items-center gap-4', [
      ShadAvatar(className: 'size-14!', [
        if (person.photo case final photo?)
          ShadAvatarImage(src: photo, alt: 'Portrait of ${person.name}')
        else
          ShadAvatarFallback([
            span(
              attributes: const {'aria-hidden': 'true'},
              [_t(person.initials)],
            ),
          ]),
      ]),
      div([
        h2(classes: 'text-lg font-bold', [_t(person.name)]),
        p(classes: 'text-muted-foreground', [_t(person.role)]),
      ]),
    ]),
  ]);
}

/// A link that looks like the shadcn button. `ShadButton` makes a
/// `<button>`, which cannot be a link, so this has the same classes on an
/// `<a>`, as shadcn/ui does with `asChild`.
class LinkButton extends StatelessComponent {
  const LinkButton(this.label, {required this.href, super.key});

  final String label;
  final String href;

  @override
  Component build(BuildContext context) => a(
    href: href,
    classes: cn([
      'inline-flex h-9 shrink-0 items-center justify-center gap-2 rounded-md',
      'px-4 py-2 text-sm font-medium whitespace-nowrap outline-none',
      'bg-primary text-primary-foreground hover:bg-primary/90',
      'focus-visible:ring-[3px] focus-visible:ring-ring/50',
    ]),
    attributes: const {'data-slot': 'button'},
    [_t(label)],
  );
}
