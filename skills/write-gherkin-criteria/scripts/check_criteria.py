"""Check Markdown acceptance criteria and optionally export Cucumber features."""

# Adapted from NakamaDevs/atode, scripts/lint_gherkin.py. See LICENSE.

import argparse
import re
import sys
from collections.abc import Iterator
from pathlib import Path

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
ID = r"(?=[^ ]*[0-9])[A-Za-z0-9]+(?:[._/-][A-Za-z0-9]+)*"
TITLE = re.compile(rf"Scenario: ({ID}) (\S.*)")
LEGACY = re.compile(r"^\s*(?:[-*] )?\*\*(?:[\w.-]+-)?AC-?\d+[a-z]?(?:\.|\*\*)")
ORDER = ("Given", "When", "Then")


def blocks(path: Path, lines: list[str]) -> Iterator[tuple[int, list[str]]]:
    """Yield line numbers and contents. Ignore examples inside other fences."""
    numbered = enumerate(lines, 1)
    for number, line in numbered:
        match = FENCE.match(line)
        if not match:
            if LEGACY.match(line) or line.lstrip().startswith("Scenario:"):
                raise ValueError(
                    f"{path}:{number}: put the criterion in a gherkin block"
                )
            continue
        fence, language = match.groups()
        language = language.strip().lower()
        if language == "gherkin" and line != "```gherkin":
            raise ValueError(f"{path}:{number}: use ```gherkin")
        for end, content in numbered:
            if language not in (
                "gherkin",
                "markdown",
                "md",
            ) and content.lstrip().startswith("Scenario:"):
                raise ValueError(f"{path}:{end}: use a gherkin block for this scenario")
            closing = FENCE.match(content)
            if closing and closing[1].startswith(fence) and not closing[2].strip():
                if language == "gherkin":
                    if content != "```":
                        raise ValueError(f"{path}:{end}: close the block with ```")
                    yield number + 1, lines[number : end - 1]
                break
        else:
            raise ValueError(f"{path}:{number}: unclosed {fence} block")


def check_block(path: Path, start: int, lines: list[str]) -> str:
    """Require one criterion per block, with one or more distinct examples."""
    names = set()
    criterion = None
    need_title = True
    steps = 0
    columns = None
    for number, line in enumerate(lines, start):
        at = f"{path}:{number}"
        if line != line.rstrip() or "\t" in line:
            raise ValueError(f"{at}: remove tabs and trailing spaces")
        if need_title:
            match = TITLE.fullmatch(line)
            if not match:
                raise ValueError(f"{at}: expected Scenario: <ID> <name>")
            if criterion and criterion != match[1]:
                raise ValueError(f"{at}: start a new block for {match[1]}")
            criterion = match[1]
            if match[2] in names:
                raise ValueError(f"{at}: duplicate scenario name for {criterion}")
            names.add(match[2])
            need_title = False
            steps = 0
        elif line.startswith("    |") and steps:
            # Count only real separators. Leave escaped pipes intact on export.
            row = line.replace("\\\\", "x").replace("\\|", "x")
            if not re.fullmatch(r"    (?:\| [^|]+ )+\|", row):
                raise ValueError(f"{at}: use | value | for each table cell")
            width = row.count("|") - 1
            if columns is not None and columns != width:
                raise ValueError(f"{at}: expected {columns} table columns")
            columns = width
        elif not line and steps == len(ORDER):
            need_title = True
        else:
            columns = None
            step = re.fullmatch(r"  (Given|When|Then|And|But) \S.*", line)
            if step and steps in (1, 3) and step[1] in ("And", "But"):
                continue
            expected = ORDER[steps] if steps < len(ORDER) else "And or But"
            if not step or step[1] != expected:
                raise ValueError(
                    f"{at}: expected {expected} with two spaces of indentation"
                )
            steps += 1

    end = f"{path}:{start + len(lines)}"
    if need_title or not criterion:
        raise ValueError(f"{end}: expected a scenario")
    if steps < len(ORDER):
        raise ValueError(f"{end}: expected {ORDER[steps]}")
    return criterion


def collect(source: Path) -> tuple[dict[Path, str], set[str]]:
    """Check every source before writing any output."""
    if source.is_dir():
        base = source
        paths = sorted(source.rglob("*.md"))
    elif source.is_file() and source.suffix == ".md":
        base = source.parent
        paths = [source]
    else:
        raise ValueError(f"{source}: expected a Markdown file or a spec directory")
    if not paths:
        raise ValueError(f"{source}: no Markdown specs found")

    features = {}
    ids = {}
    for path in paths:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        title = lines[0][2:].replace("`", "").strip() if lines else ""
        if not title or not lines[0].startswith("# "):
            raise ValueError(f"{path}:1: expected a feature heading")
        scenarios = []
        for start, block in blocks(path, lines):
            criterion = check_block(path, start, block)
            if criterion in ids:
                raise ValueError(
                    f"{path}:{start}: {criterion} already defined at {ids[criterion]}"
                )
            ids[criterion] = f"{path}:{start}"
            scenarios.append("\n".join("  " + line if line else "" for line in block))
        if not scenarios:
            raise ValueError(f"{path}:1: no Gherkin scenarios")
        name = path.relative_to(base).with_suffix(".feature")
        features[name] = f"Feature: {title}\n\n" + "\n\n".join(scenarios) + "\n"
    return features, set(ids)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "source", type=Path, help="one .md file or a directory of specs"
    )
    parser.add_argument(
        "--ids", action="store_true", help="print only the sorted criterion IDs"
    )
    parser.add_argument(
        "--export",
        type=Path,
        metavar="DIR",
        help="write one .feature per spec to a new directory",
    )
    args = parser.parse_args()
    try:
        features, ids = collect(args.source)
        if args.export:
            # A fresh directory prevents stale features and protects handwritten files.
            args.export.mkdir(parents=True, exist_ok=False)
            for name, text in features.items():
                output = args.export / name
                output.parent.mkdir(parents=True, exist_ok=True)
                with output.open("x", encoding="utf-8", newline="\n") as stream:
                    stream.write(text)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    if args.ids:
        print("\n".join(sorted(ids)))
    else:
        count = sum(text.count("\n  Scenario: ") for text in features.values())
        print(f"Criteria: {len(ids)}. Scenarios: {count}. Specs: {len(features)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
