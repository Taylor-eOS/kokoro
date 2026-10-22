def check_patterns(content):
    checks = [
        {
            "patterns": [" i ", " ii ", " iii ", " iv ", " v ", " vi ", " vii ", " viii ", " ix ", " x "],
            "message": f"The file '{input_file}' appears to contain spoken numerals."
        },
        {
            "patterns": [" et al "],
            "message": f"The file '{input_file}' appears to contain citations."
        }
    ]
    for check in checks:
        found = False
        for pattern in check["patterns"]:
            if pattern in content:
                found = True
                break
        if found:
            print("Warning: " + check["message"])
            input("Press Enter to continue or Ctrl+C to stop.")

