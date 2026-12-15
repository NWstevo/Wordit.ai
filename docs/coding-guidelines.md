# Coding guidelines

<!-- Outline. Replace each list of notes with your own text. -->

## 1. Purpose

- One or two sentences on who the document is for and when to read it.
- Link to [CONTRIBUTING.md](../CONTRIBUTING.md) for commits, so you don't repeat it here.

## 2. Tools and checks

- The four tools: Black, Pylint, mypy and pytest. Say what each one checks.
- The commands to run before you commit, the same ones as in
  [ci.yml](../.github/workflows/ci.yml).
- Rule: a change isn't finished until all four pass in CI.

## 3. Code style

- Formatting: whatever Black outputs. No manual style debates.
- Naming: modules, functions, classes and constants. Look at `bible.py` and
  `review.py` to see what you already do.
- Type hints: where they're required (public functions? all of them?).
- Docstrings: when you need one, what goes in it, and the full-stop rule.
- Comments: when to write one, and when to rename instead.

## 4. Design rules

- Keep core logic apart from input and output. Detection works on plain text,
  so speech can be added later.
- Pass in anything a test needs to control: the clock, the log path, file
  locations. Use the decision-log fake clock as the example.
- Keep data separate from code: translations are JSON files with one shared
  structure, so adding a translation needs no code change.
- Keep approval behind an interface, so the phase 1 operator approval can be
  swapped out later.
- Keep phase 1 predictable: no guessing at name variants, and when a reference
  isn't supported, say so rather than guess.

## 5. Testing

- The folder layout: what goes in `unit/`, `integration/` and `e2e/`, with one
  example of each.
- Run the tests before and after every change. This is the refactoring workflow.
- Tests never touch real files: use `tmp_path`, `capsys` and fakes.
- When to use `parametrize` and ids, and the labelled sentence dataset as
  ground truth.
- Coverage expectations, if you have a target.

## 6. Error handling and user messages

- What happens with invalid input, such as "No reference found."
- Rules for prompt text, such as trailing spaces and wording.

## 7. Recording decisions

- When a choice needs a full record in `docs/decisions/` and when a row in the
  progress-log table is enough.
- The record template: Status, Context, Options, Decision, Consequences, copied
  from [001](decisions/001-bible-translation.md).
- Note that `decisions.log` is the app's output, not this.

## 8. Use of AI

- What AI may do (review, explain) and what it may not (write production code).
- Point to the README disclosure.
