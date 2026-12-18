import argparse
import logging
import os
import re
import sys
from pathlib import Path

SECRET_PATTERNS = {
    "API Key": re.compile(
        r"""(?i)\b(?:api[_-]?key|apikey)\b\s*[:=]\s*['"]?([A-Za-z0-9_\-]{12,})"""
    ),
    "Password": re.compile(
        r"""(?i)\b(?:password|passwd|pwd)\b\s*[:=]\s*['"]([^'"]{4,})['"]"""
    ),
    "Token": re.compile(
        r"""(?i)\b(?:access[_-]?token|auth[_-]?token|token|client[_-]?secret)\b\s*[:=]\s*['"]?([A-Za-z0-9_\-\.]{12,})"""
    ),
    "AWS Access Key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub Token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    "Slack Token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "Stripe Secret Key": re.compile(r"\bsk_live_[A-Za-z0-9]{16,}\b"),
    "Private Key": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"
    )
}

DEFAULT_IGNORES = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".mypy_cache",
    ".pytest_cache"
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Scan files and directories for hardcoded secrets."
    )

    parser.add_argument(
        "path",
        help="File or directory to scan"
    )

    parser.add_argument(
        "-i",
        "--ignore",
        action="append",
        default=[],
        help="Directory name to skip"
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable detailed logging"
    )

    return parser.parse_args()


def iter_files(target, ignored_names):
    if target.is_file():
        yield target
        return

    for current_dir, dir_names, file_names in os.walk(target):
        dir_names[:] = [
            name for name in dir_names
            if name not in ignored_names
            and not (Path(current_dir) / name).is_symlink()
        ]

        for file_name in file_names:
            candidate = Path(current_dir) / file_name

            if candidate.is_file() and not candidate.is_symlink():
                yield candidate


def scan_file(path):
    findings = []

    try:
        with path.open("r", encoding="utf-8", errors="ignore") as file:
            for line_number, line in enumerate(file, start=1):

                for label, pattern in SECRET_PATTERNS.items():
                    for match in pattern.finditer(line):

                        if match.lastindex:
                            secret = match.group(1)
                        else:
                            secret = match.group(0)

                        findings.append(
                            (line_number, label, secret.strip())
                        )

    except OSError as error:
        logging.warning("Could not read %s: %s", path, error)

    return findings


def main():
    args = parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    target = Path(args.path).expanduser()

    if not target.exists():
        logging.error("Path does not exist: %s", target)
        return 2

    if not target.is_file() and not target.is_dir():
        logging.error("Invalid file or directory: %s", target)
        return 2

    ignored_names = DEFAULT_IGNORES.union(args.ignore)

    total_files = 0
    total_findings = 0

    print("\nSecret Scan Report")
    print("=" * 80)

    for file_path in iter_files(target, ignored_names):
        total_files += 1

        findings = scan_file(file_path)

        for line_number, label, secret in findings:
            total_findings += 1

            print(f"File:    {file_path}")
            print(f"Line:    {line_number}")
            print(f"Type:    {label}")
            print(f"Match:   {secret}")
            print("-" * 80)

    print(f"Files scanned: {total_files}")
    print(f"Findings:      {total_findings}")

    if total_findings:
        print("\nPotential hardcoded secrets were detected.")
        print("Review all findings manually.")
        print("Treat this report as sensitive.")
    else:
        print("\nNo matching patterns found.")

    return 1 if total_findings else 0


if __name__ == "__main__":
    sys.exit(main())