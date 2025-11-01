# Local Networking Mailing Server (Python)
This package provides a **minimal** SMTP server (for receiving messages on a local network) and a tiny HTTP viewer to read received messages. **This is for testing and learning only.** Do **not** expose this to the public Internet—see Security below.

## Features
- Minimal SMTP implementation (HELO/EHLO, MAIL FROM, RCPT TO, DATA, QUIT) listening on port `2525` by default.
- Stores incoming messages as `.eml` files into `mailbox/` and keeps metadata in `mailbox/index.sqlite`.
- Simple HTTP viewer on port `8080` to list and view messages (no auth by default).
- Single-file runner: `run_server.py` to start both SMTP and HTTP services in the foreground.

## Requirements
- Python 3.8+ (only uses standard library)
- Run on a trusted local network or localhost only.

## Quick start
```bash
# from the project root
python run_server.py
```
Open `http://localhost:8080/` in your browser to view received messages. Send mail via an SMTP client at `localhost:2525` (or from another machine in your local network to the host's IP on port 2525).

## Security & warnings (READ THIS)
- **DO NOT** run this on a public server or with firewall ports open to the internet.
- This server does not implement authentication, rate-limiting, TLS, or spam protections.
- It accepts arbitrary messages and writes them to disk; treat data on disk as untrusted.
- Bind addresses can be changed in `run_server.py` (defaults to `127.0.0.1` for safety).

## Files
- `run_server.py` — main entry point
- `smtp_server.py` — minimal SMTP implementation
- `http_viewer.py` — HTTP interface to list and view messages
- `mailbox/` — directory where `.eml` files are stored (created on first run)
- `README.md` — this file

## License
MIT — educational use only
