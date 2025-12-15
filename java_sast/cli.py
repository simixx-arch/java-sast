import argparse
from java_sast.runner import run_scan

def main():
    parser = argparse.ArgumentParser(
        description="Hybrid Java SAST Scanner"
    )

    parser.add_argument(
        "command",
        choices=["scan"],
        help="Action to perform"
    )

    parser.add_argument(
        "path",
        help="Path to Java source code"
    )

    parser.add_argument(
        "--auto",
        action="store_true",
        help="Use Semgrep auto rules (internet required)"
    )

    args = parser.parse_args()

    if args.command == "scan":
        run_scan(args.path, use_auto=args.auto)
