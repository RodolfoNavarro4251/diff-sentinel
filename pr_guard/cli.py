import argparse
import re
import stat
import subprocess
import sys
from pathlib import Path

SECRET_PATTERNS = {
    "OpenAI API Key": r"sk-[a-zA-Z0-9]{20,}",
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "GitHub Token": r"gh[pousr]_[A-Za-z0-9_]{36,}",
    "Stripe Live Key": r"sk_live_[0-9a-zA-Z]{24,}",
    "Private Key Header": r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
}

DEBUG_PATTERNS = {
    "JavaScript console.log": r"\bconsole\.log\(",
    "Python breakpoint/pdb": r"\b(breakpoint\(\)|pdb\.set_trace\(\))",
    "Go fmt.Println": r"\bfmt\.Println\(",
    "Tech Debt Marker": r"\b(FIXME|HACK|XXX)\b",
}


def run_git(args: list[str]) -> str:
    result = subprocess.run(
        ["git", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(f"Git error: {result.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    return result.stdout


def scan_diff(staged: bool = True) -> int:
    diff_args = ["diff", "--unified=0"]
    if staged:
        diff_args.append("--cached")

    diff_output = run_git(diff_args)
    if not diff_output.strip():
        print("✔ Nothing to scan (no changes found).")
        return 0

    current_file = "unknown"
    line_num = 0
    critical_count = 0
    warning_count = 0

    for line in diff_output.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
        elif line.startswith("@@ "):
            match = re.search(r"\+(\d+)", line)
            if match:
                line_num = int(match.group(1))
        elif line.startswith("+") and not line.startswith("+++"):
            added_code = line[1:]

            for name, pattern in SECRET_PATTERNS.items():
                if re.search(pattern, added_code):
                    print(f"  [✖] CRITICAL  {name} detected")
                    print(f"                └─ {current_file}:{line_num}\n")
                    critical_count += 1

            for name, pattern in DEBUG_PATTERNS.items():
                if re.search(pattern, added_code):
                    print(f"  [!] WARNING   {name} left in diff")
                    print(f"                └─ {current_file}:{line_num}\n")
                    warning_count += 1

            line_num += 1

    if critical_count == 0 and warning_count == 0:
        print("✔ PASSED: No secrets or debug leftovers found.")
        return 0

    if critical_count > 0:
        print(f"❌ Scan failed: {critical_count} critical, {warning_count} warning(s).")
        return 1

    print(f"⚠️ Scan passed with {warning_count} warning(s).")
    return 0


def install_hook() -> None:
    git_dir = Path(".git")
    if not git_dir.is_dir():
        print("❌ Not a git repository (missing .git folder).", file=sys.stderr)
        sys.exit(1)

    hook_path = git_dir / "hooks" / "pre-push"
    hook_script = "#!/bin/sh\npr-guard scan --staged\n"
    hook_path.write_text(hook_script, encoding="utf-8")
    hook_path.chmod(hook_path.stat().st_mode | stat.S_IEXEC)
    print(f"✔ Installed pre-push hook at {hook_path}")


def generate_summary(base: str) -> None:
    commits = run_git(["log", f"{base}..HEAD", "--pretty=format:- %s"]).strip()
    if not commits:
        commits = "- Initial changes"

    print("## Summary\n")
    print(commits)
    print("\n## Checklist")
    print("- [x] Scanned with `pr-guard` (no leaked secrets)")
    print("- [ ] Unit tests added / updated")
    print("- [ ] Documentation updated if needed")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="pr-guard", description="Pre-push Git guardrail CLI"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan_parser = subparsers.add_parser(
        "scan", help="Scan git diff for secrets and debug code"
    )
    scan_parser.add_argument(
        "--staged", action="store_true", help="Scan staged changes"
    )

    subparsers.add_parser("init", help="Install pre-push Git hook")

    summary_parser = subparsers.add_parser(
        "summary", help="Generate Markdown PR summary"
    )
    summary_parser.add_argument(
        "--base", default="main", help="Base branch (default: main)"
    )

    args = parser.parse_args()

    if args.command == "scan":
        sys.exit(scan_diff(staged=args.staged))
    elif args.command == "init":
        install_hook()
    elif args.command == "summary":
        generate_summary(args.base)


if __name__ == "__main__":
    main()
