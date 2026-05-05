# Lab — Refactor a Smelly Pytest Test Suite

## Goal

Improve the quality of a provided pytest test suite without changing the production behavior.

## Tasks

1. Run the provided test suite.
2. Identify the test smells present in it.
3. Refactor the suite to improve its design.
4. Preserve the tested behavior.
5. Write a short note explaining your main changes.

## Deliverables

Submit:

- the refactored pytest test file
- a short Markdown note with:
  - detected smells
  - main refactorings performed
  - remaining trade-offs, if any

## Suggested tool

Run `pytest-smell` on the original suite and, if possible, on the refactored suite.

Example:

```bash
pip install pytest-smell
pytest-smell
```

Use the tool output as support for your analysis, not as unquestionable truth.