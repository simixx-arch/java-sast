def print_semgrep_findings(findings):
    if not findings:
        print("[+] No security issues found")
        return

    print("\n" + "=" * 30)
    print("🔍 Java SAST Findings (Semgrep)")
    print("=" * 30 + "\n")

    for idx, f in enumerate(findings, start=1):
        extra = f.get("extra", {})
        metadata = extra.get("metadata", {})

        print(f"[{idx}] {extra.get('message', 'Issue')}")
        print("-" * 40)

        print(f"Rule ID   : {f.get('check_id')}")
        print(f"Severity  : {extra.get('severity')}")
        print(f"Confidence: {metadata.get('confidence', 'N/A')}")
        print(f"File      : {f.get('path')}")
        print(f"Line      : {f.get('start', {}).get('line')}")

        # Code snippet
        lines = f.get("extra", {}).get("lines")
        if lines:
            print("\nCode:")
            print(f"    {lines.strip()}")

        # Explanation
        if metadata.get("cwe"):
            print("\nCWE:")
            for cwe in metadata["cwe"]:
                print(f"  - {cwe}")

        if metadata.get("owasp"):
            print("\nOWASP:")
            for o in metadata["owasp"]:
                print(f"  - {o}")

        print("-" * 40 + "\n")

    print("Summary:")
    print(f"- Total findings: {len(findings)}")
