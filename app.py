import hashlib
import json
import os
from datetime import datetime, timezone
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    stamp_record = None
    stamp_json = None
    verify_result = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "stamp":
            uploaded_file = request.files.get("file")
            if uploaded_file and uploaded_file.filename:
                file_bytes = uploaded_file.read()
                stamp_record = {
                    "file": uploaded_file.filename,
                    "size_bytes": len(file_bytes),
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "sha256": hashlib.sha256(file_bytes).hexdigest(),
                }
                stamp_json = json.dumps(stamp_record, indent=4)

        elif action == "verify":
            target_file = request.files.get("target_file")
            record_file = request.files.get("record_file")

            if target_file and record_file:
                try:
                    expected_data = json.loads(record_file.read().decode("utf-8"))
                    actual_hash = hashlib.sha256(target_file.read()).hexdigest()
                    expected_hash = expected_data.get("sha256")

                    if actual_hash == expected_hash:
                        verify_result = {
                            "status": "valid",
                            "message": f"VERIFIED: '{target_file.filename}' matches the audit record.",
                            "timestamp": expected_data.get("timestamp_utc", "Unknown"),
                        }
                    else:
                        verify_result = {
                            "status": "tampered",
                            "message": f"WARNING: '{target_file.filename}' does NOT match the audit record!",
                            "expected": expected_hash,
                            "actual": actual_hash,
                        }
                except Exception:
                    verify_result = {
                        "status": "error",
                        "message": "Invalid JSON audit record file.",
                    }

    return render_template(
        "index.html",
        stamp_record=stamp_record,
        stamp_json=stamp_json,
        verify_result=verify_result,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

