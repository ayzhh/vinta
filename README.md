# File Audit Vault

A lightweight, local-first Python CLI tool for generating tamper-evident SHA-256 audit logs and verifying file integrity.

## Features
- **Cryptographic Stamping:** Generates a unique SHA-256 fingerprint, byte size, and UTC timestamp for any file.
- **Persistent Audit Log:** Appends structured verification records to `audit_log.json` without duplicating or uploading your files.
- **Tamper Detection:** Recalculates a file's fingerprint and compares it against the recorded hash to flag any unauthorized or accidental edits.

## Usage

**Stamp a file:**
```bash
python vault.py stamp <filename>

	
