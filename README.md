# HTML File Validator

A Python command-line HTML validator developed for a Data Structures and Algorithms assignment. It uses a single-pass, flag-based parser and a custom stack to validate HTML under the assignment rules.

## Requirements

Python 3. No external dependencies.

## Usage

Run from the project root:

```sh
python main.py <path-to-html-file>
```

Provide exactly one `.html` file encoded in UTF-8. Use quotes around paths containing spaces.

The program validates the doctype, document structure, tag syntax and nesting, void elements, quoted attributes, comments and text placement. It prints `Valid HTML under the assignment rules` on success or reports the first error, including its line number for HTML errors.

Exit codes: `0` for valid HTML, `1` for failure.

## Testing

The `tests/` directory contains 3 valid and 9 invalid HTML examples.

```sh
python main.py tests/valid/basic.html
python main.py tests/invalid/mismatched_tags.html
```

## Project Structure

- `main.py` — Command-line input and file handling.
- `validator.py` — HTML parsing and validation.
- `stack.py` — Custom stack implementation.
- `data/` — Void element definitions.
- `utils/` — Utility functions.
- `tests/` — Valid and invalid HTML test files.

This is an assignment-specific validator, not a full HTML5 conformance checker.
