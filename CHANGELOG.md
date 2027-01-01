# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com),
and this project adheres to [Semantic Versioning](https://semver.org).

## [0.1.0] - 2026-12-31

### Added
- Initial release of `pr-guard` CLI.
- Staged `git diff` scanner (`pr-guard scan --staged`) for OpenAI, AWS, GitHub, Stripe, and private key leaks.
- Debug statement and tech-debt detection (`console.log`, `breakpoint()`, `FIXME`, `HACK`).
- One-command pre-push Git hook installer (`pr-guard init`).
- Automated Markdown PR description generator (`pr-guard summary`).
