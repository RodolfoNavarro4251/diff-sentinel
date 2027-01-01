# Contributing to `pr-guard`

Thank you for considering contributing to `pr-guard`!

## Local Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com
   cd pr-guard
   ```

2. Install in editable mode:
   ```bash
   pip install -e .
   ```

3. Run the test suite before submitting a PR:
   ```bash
   python -m unittest discover -s tests -v
   ```

## Pull Request Guidelines

- Keep PRs focused on a single feature or bug fix.
- Add unit tests in `tests/` for any new regex rules or CLI flags.
- Ensure `ruff check .` passes without warnings.
