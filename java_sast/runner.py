from java_sast.env_check import check_environment
from java_sast.config import get_semgrep_bin, SEMGREP_RULES
from java_sast.report.formatter import print_semgrep_findings
import subprocess
import json
import sys
from pathlib import Path


def run_semgrep(target: Path, use_auto: bool):
    semgrep_bin = get_semgrep_bin()

    if use_auto:
        print("[*] Using Semgrep AUTO rules (internet required)")
        cmd = [
            str(semgrep_bin),
            "scan",
            "--config", "auto",
            "--json",
            str(target)
        ]
    else:
        cmd = [
            str(semgrep_bin),
            "scan",
            "--config", str(SEMGREP_RULES),
            "--json",
            str(target)
        ]

    return subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )


def run_scan(path: str, use_auto: bool = False):
    print("[*] Starting Java SAST scan")
    check_environment()

    target = Path(path).resolve()
    if not target.exists():
        print("[!] Target path does not exist")
        sys.exit(1)

    print(f"[*] Target path: {target}")

    print("[*] Running Semgrep...")
    result = run_semgrep(target, use_auto)


    # Semgrep exit codes:
    # 0 = no findings
    # 1 = findings found
    # >=2 = execution/config error
    if result.returncode >= 2:
        print("[!] Semgrep execution error")
        print("---- Semgrep stderr ----")
        print(result.stderr.strip())
        print("------------------------")
        sys.exit(1)

    # Parse findings safely
    try:
        findings = json.loads(result.stdout).get("results", [])
    except json.JSONDecodeError:
        print("[!] Failed to parse Semgrep output")
        sys.exit(1)

    print(f"[+] Semgrep findings: {len(findings)}")
    print_semgrep_findings(findings)
