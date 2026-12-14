---
name: write-gherkin-criteria
description: "Write, convert or review acceptance criteria (ACs) as named Given/When/Then scenarios. Use for Gherkin in Markdown specs, repository-wide migrations, linting and Cucumber feature export. Preserve IDs, constraints and test evidence."
---

# Write Gherkin acceptance criteria

## Choose the scope

Read the requested specs, adjacent examples and test names. Find the project's format and validation commands.
For a review, report findings with file and line numbers. Edit only when the request calls for changes.

- For native `.feature` files, keep the project's dialect, tags, hooks and step vocabulary. Use its parser and linter.
- For Markdown, follow the existing convention. Use the format below when the project needs one.
- When converting a repository, inventory definitions before editing. Record their IDs, source files, conditions, outcomes and proof notes.
  Distinguish definitions from references in tests, release records and examples.

## Write the behavior

Give each scenario a short name that describes one result. Express the initial state with `Given` and one action with `When`.
Use `Then` for an observable result. Add `And` or `But` for more conditions or outcomes.

Split distinct paths into separate scenarios under the same ID. Keep exact messages, units, thresholds, timing and exceptions.
Test both sides of a boundary when the source defines them. Flag open decisions instead of guessing an outcome.
Keep withdrawn requirements historical. Preserve manual checks, skipped cases and gaps in test coverage.

For example, a library holds 100 pages. Users can open any page they save.
At capacity the library keeps its pages, refuses additions and shows "Library full."

````markdown
# Library capacity

```gherkin
Scenario: LIB-AC7 Save the last page that fits
  Given my library contains 99 pages
  When I save a new page
  Then my library contains 100 pages
  And I can open the new page

Scenario: LIB-AC7 Refuse another page at capacity
  Given my library contains 100 pages
  When I save a new page
  Then I see "Library full."
  And my library still contains the original 100 pages
```

Proof: The boundary tests are pending.
````

Use one `gherkin` block per criterion. Repeat its ID on every `Scenario:` line.
Separate scenarios with one blank line. Indent steps with two spaces and table rows with four.
Give each table row the same number of cells. A step table supplies data to one step.
Use separate scenarios when each row needs an independent result.

Keep links, rationale and evidence outside the block. Keep one editable source for each behavior.
If two files use the same local ID, check them separately. Never renumber them silently.

## Check the result

Prefer project checks. For example, Atode provides `mise run lint:gherkin` and `mise run gherkin:export`.
If the project lacks a check, [check_criteria.py](scripts/check_criteria.py) checks the English Markdown format above with Python 3.10+.

Set `SKILL_DIR` to the directory containing this skill's `SKILL.md`. Run from the target project.
Pass one `.md` file or a directory containing only specs. The checker reads subdirectories.

```sh
python3 "$SKILL_DIR/scripts/check_criteria.py" docs/specs
python3 "$SKILL_DIR/scripts/check_criteria.py" docs/specs --ids
```

The checker expects a level-one heading on line one and IDs such as `AC1`, `LIB-AC7a` or `APP-2.1`.
It reports errors at the Markdown line. For other formats, preserve the project's IDs and use its own checks.

Compare the final ID list with the inventory. Investigate missing or extra IDs, duplicates and unmatched test references.
Review the steps against the source. Equal counts alone can hide a changed rule or a lost example.

For a requested export or an independent check, choose a new output directory.
The checker creates one `.feature` file per spec and refuses to overwrite an existing directory.
If `gherkin-lint` is available, use the project configuration or the [bundled rules](assets/gherkin-lintrc.json).

```sh
python3 "$SKILL_DIR/scripts/check_criteria.py" docs/specs --export build/gherkin-check &&
  gherkin-lint --config "$SKILL_DIR/assets/gherkin-lintrc.json" build/gherkin-check
```

Confirm the linter read the expected files. If asked to add project checks, use the project's normal verification command.
Keep checks independent of local skill paths. Test a valid spec and a failure in a temporary copy.

Report the scope, checks run and remaining gaps.
Parsing scenarios checks their structure. Only report behavior as passing when a test or manual check supports it.
