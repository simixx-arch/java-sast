def parse_semgrep_output(raw_json):
    return raw_json.get("results", [])
