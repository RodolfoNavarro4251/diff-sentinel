<div align="center">

# 🛡️ pr-guard

**Zero-dependency pre-push CLI guardrail that catches leaked secrets, debug leftovers, and messy PRs before they hit GitHub.**

[![CI Status](https://shields.io)](https://github.com/RodolfoNavarro4251/diff-sentinel/releases/)
[![Python 3.10+](https://shields.io)](https://python.org)
[![License: MIT](https://shields.io)](https://github.com/RodolfoNavarro4251/diff-sentinel/blob/main/LICENSE)
[![Code style: ruff](https://shields.io)](https://github.com/RodolfoNavarro4251/diff-sentinel/releases/)

### 📥 Direct Downloads (Windows & CLI)

[![Download MSI](https://shields.io)](https://github.com/RodolfoNavarro4251/diff-sentinel/releases/download/v0.1.0/pr-guard-0.1.0-x64.msi)
[![Download EXE](https://shields.io)](https://github.com/RodolfoNavarro4251/diff-sentinel/releases/download/v0.1.0/pr-guard-0.1.0-win64.exe)
[![Download PS1](https://shields.io)](https://github.com/RodolfoNavarro4251/diff-sentinel/releases/download/v0.1.0/install.ps1)

[Quick Start](#-quick-start) • [What It Catches](#-what-it-catches) • [Configuration](#%EF%B8%8F-configuration) • [Roadmap](#-roadmap)

</div>

---

## ⚡ Why `pr-guard`?

Code reviews in fast-moving teams often get bottlenecked by avoidable mistakes—accidental API keys in `git diff`, leftover `console.log()` statements, or vague Pull Request descriptions.

`pr-guard` runs locally as a **sub-50ms Git hook** before every push:
* **100% Local & Private:** Your diffs never leave your machine. No external API calls.
* **Zero Bloat:** Built purely on standard libraries—installs in seconds.
* **Actionable Output:** Pinpoints exact file names, line numbers, and severity levels.

---

## 🖥️ Terminal Preview

```text
$ pr-guard scan --staged

🔍 Scanning 4 staged files (182 lines changed)...

  [✖] CRITICAL  Potential OpenAI API Key detected
                └─ src/services/llm_client.py:27

  [!] WARNING   Debug statement left in production code (console.log)
                └─ frontend/src/hooks/useAuth.ts:84

  [✔] PASSED    No large binary files (>5MB)
  [✔] PASSED    No unresolved merge conflict markers

❌ Push aborted: 1 critical issue found. Run with --fix-notes to generate a PR checklist.
```

---

## 🚀 Quick Start

### Option 1: One-Line PowerShell Install (Windows)
```powershell
irm https://github.com/RodolfoNavarro4251/diff-sentinel/releases/ | iex
```

### Option 2: Install via Python / pip
```bash
git clone https://github.com/RodolfoNavarro4251/diff-sentinel/releases/
cd pr-guard
pip install -e .
```

### Enable automatic pre-push protection
Run this inside any Git repository to attach `pr-guard` to `.git/hooks/pre-push`:
```bash
pr-guard init
```

### Manual scan & PR summary
```bash
# Scan only staged changes
pr-guard scan --staged

# Generate a clean Markdown PR description from recent commits
pr-guard summary --base main
```

---

## 🔍 What It Catches

| Category | Examples Detected | Default Severity |
| :--- | :--- | :---: |
| **Cloud & AI Keys** | AWS Access Keys, OpenAI (`sk-...`), Anthropic, Stripe, GitHub PATs | 🔴 `CRITICAL` (Blocks push) |
| **Auth & Crypto** | Private RSA/SSH keys (`BEGIN PRIVATE KEY`), JWT secrets, DB URIs | 🔴 `CRITICAL` (Blocks push) |
| **Debug Leftovers** | `console.log()`, `breakpoint()`, `pdb.set_trace()`, `fmt.Println()` | 🟡 `WARNING` |
| **Tech Debt Markers** | Newly added `FIXME`, `HACK`, or `XXX` comments in diff | 🟡 `WARNING` |
| **Repo Hygiene** | Accidental `.env` files, large binaries (`>5MB`), conflict markers | 🔴 `CRITICAL` (Blocks push) |

---

## ⚙️ Configuration

Copy `.prguard.toml.example` to `.prguard.toml` in your project root to customize rules or ignore test fixtures:

```toml
[scan]
fail_on_warning = false
max_file_size_mb = 5

[ignore]
paths = [
  "tests/fixtures/*",
  "docs/examples/*"
]
```

---

## 🗺️ Roadmap

- [x] High-entropy & regex secret detection engine
- [x] One-command Git hook installer (`pr-guard init`)
- [x] Auto-generated PR Markdown checklist (`pr-guard summary`)
- [ ] Custom rule definitions via `.prguard.toml`
- [ ] Official GitHub Action wrapper for CI enforcement

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/RodolfoNavarro4251/diff-sentinel/releases/) or submit a Pull Request. See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup details.

## 📄 License

Distributed under the **MIT License**. See [LICENSE](https://github.com/RodolfoNavarro4251/diff-sentinel/blob/main/LICENSE) for more information.
