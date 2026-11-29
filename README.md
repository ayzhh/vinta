# File Audit Vault

A lightweight cryptographic file-stamping and integrity verification tool built with Python and Flask. Generate tamper-evident SHA-256 fingerprints, export verifiable JSON proof records, and check files for unauthorized or accidental modifications.

**Live Demo:** https://file-audit-vault.onrender.com/  
*(Note: Hosted on Render's free tier—may take ~30–60 seconds to wake up on first visit.)*

## Features
- **In-Memory Web App (`app.py`):** Upload any file in the browser to generate a SHA-256 fingerprint and UTC timestamp, download a standalone `audit_record.json` proof file, and verify files without storing user uploads on the server.
- **Command-Line Tool (`vault.py`):** Run offline audits directly from the terminal and maintain a persistent `audit_log.json` history.
- **Tamper Detection:** Recalculates a file's SHA-256 hash and compares it against its recorded proof to flag even a single byte of change.

## Project Structure
```text
├── app.py               # Flask web server (in-memory hashing & verification)
├── templates/
│   └── index.html       # Web UI (HTML/CSS + JSON record downloader)
├── vault.py             # Standalone Python CLI tool
├── requirements.txt     # Python dependencies (Flask, Gunicorn)
└── Procfile             # Production server entrypoint for Render
