// Builds the site into build/site.
import 'dart:io';

import 'package:shadcn_site_template/build.dart';
import 'package:shadcn_site_template/site.dart';

const people = [
  Person(name: 'Ada Example', role: 'Engineer'),
  Person(name: 'Sam Sample', role: 'Designer'),
];

Future<void> main() async {
  final out = Directory('build/site');
  try {
    await buildSite(
      pages: const {'index.html': HomePage(people)},
      root: Directory.current,
      assets: Directory('web'),
      out: out,
    );
    stdout.writeln('Built the site in ${out.path}');
  } on BuildException catch (error) {
    stderr.writeln(error);
    exit(1);
  }
  // Jaspr keeps the process alive, so end it here.
  exit(0);
}
