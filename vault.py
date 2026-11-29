import hashlib
import json
import os
import sys
from datetime import datetime, timezone

LOG_FILE = "audit_log.json"


def get_fingerprint(filepath):
    with open(filepath, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def stamp_file(filepath):
    fingerprint = get_fingerprint(filepath)
    record = {
        "file": filepath,
        "size_bytes": os.path.getsize(filepath),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "sha256": fingerprint,
    }

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            records = json.load(f)
    else:
        records = []

    records.append(record)
    with open(LOG_FILE, "w") as f:
        json.dump(records, f, indent=4)

    print(f"STAMPED: '{filepath}' saved to {LOG_FILE}")
    print(f"SHA-256: {fingerprint}")


def verify_file(filepath):
    if not os.path.exists(LOG_FILE):
        print(f"Error: No {LOG_FILE} found to verify against.")
        sys.exit(1)

    with open(LOG_FILE, "r") as f:
        records = json.load(f)

    # Find matching records for this file and grab the most recent one (-1)
    matches = [r for r in records if r["file"] == filepath]
    if not matches:
        print(f"Error: '{filepath}' has never been stamped in {LOG_FILE}.")
        sys.exit(1)

    latest_record = matches[-1]
    current_fingerprint = get_fingerprint(filepath)

    if current_fingerprint == latest_record["sha256"]:
        print(f"VERIFIED: '{filepath}' matches its stamped record!")
        print(f"Stamped at: {latest_record['timestamp_utc']}")
    else:
        print(f"WARNING: '{filepath}' has been modified since it was stamped!")
        print(f"Expected: {latest_record['sha256']}")
        print(f"Actual:   {current_fingerprint}")


# Main command router
if len(sys.argv) < 3:
    print("Usage:")
    print("  python vault.py stamp <filename>")
    print("  python vault.py verify <filename>")
    sys.exit(1)

command = sys.argv[1].lower()
target_file = sys.argv[2]

if not os.path.exists(target_file):
    print(f"Error: '{target_file}' was not found.")
    sys.exit(1)

if command == "stamp":
    stamp_file(target_file)
elif command == "verify":
    verify_file(target_file)
else:
    print(f"Unknown command '{command}'. Use 'stamp' or 'verify'.")
    sys.exit(1)

