import 'dart:io';

import 'package:shadcn_site_template/build.dart';
import 'package:shadcn_site_template/site.dart';
import 'package:test/test.dart';

const people = [
  Person(name: 'Ada Example', role: 'Engineer'),
  Person(name: 'Sam Sample', role: 'Designer', photo: 'sam.jpg'),
];

void main() {
  test('the page renders the shadcn components to HTML', () async {
    final html = await renderPage(const HomePage(people));
    expect(html, startsWith('<!DOCTYPE html>'));
    expect(html, contains('data-slot="card"'));
    expect(html, contains('data-slot="badge"'));
    expect(html, contains('data-slot="avatar-fallback"'));
    expect(html, contains('alt="Portrait of Sam Sample"'));
    expect(html, contains('>AE<'));
  });

  test('the page has no script', () async {
    final html = await renderPage(const HomePage(people));
    expect(html, isNot(contains('<script')));
  });

  test('the stylesheet holds the theme and the classes in use', () async {
    final temp = Directory.systemTemp.createTempSync('shadcn-site-');
    addTearDown(() => temp.deleteSync(recursive: true));
    final out = Directory('${temp.path}/site');
    await buildSite(
      pages: const {'index.html': HomePage(people)},
      root: Directory.current,
      assets: Directory('web'),
      out: out,
    );
    final css = File('${out.path}/styles.css').readAsStringSync();
    // From styles/site.tw.css, from lib/site.dart, and from shadcn_jaspr.
    expect(css, contains('--primary:'));
    expect(css, contains('.max-w-3xl'));
    expect(css, contains('.bg-card'));
    // `caption-bottom` is a class of table.dart, which is not a source.
    expect(css, isNot(contains('.caption-bottom')));
    expect(File('${out.path}/robots.txt').existsSync(), isTrue);
  });

  test('a missing Tailwind CLI gives a plain error', () async {
    final temp = Directory.systemTemp.createTempSync('shadcn-site-');
    addTearDown(() => temp.deleteSync(recursive: true));
    expect(
      () => buildSite(
        pages: const {'index.html': HomePage(people)},
        root: Directory.current,
        assets: Directory('web'),
        out: Directory('${temp.path}/site'),
        tailwind: 'no-such-tailwind',
      ),
      throwsA(
        isA<BuildException>().having(
          (error) => error.message,
          'message',
          contains('Cannot start the Tailwind CLI'),
        ),
      ),
    );
  });
}
