from flask import Flask, render_template, send_from_directory, abort
from pathlib import Path
import sqlite3
import html
import os

app = Flask(__name__, template_folder='templates', static_folder='static')
MAILBOX_DIR = Path('mailbox')

@app.route('/')
def list_messages():
    db = MAILBOX_DIR / 'index.sqlite'
    rows = []
    if db.exists():
        conn = sqlite3.connect(db)
        c = conn.cursor()
        c.execute('SELECT id, filename, sender, recipients, timestamp FROM messages ORDER BY id DESC LIMIT 200')
        raw_rows = c.fetchall()
        conn.close()
        from time import localtime, strftime
        rows = [
            (rid, fname, sender, recipients, strftime('%Y-%m-%d %H:%M:%S', localtime(ts)))
            for rid, fname, sender, recipients, ts in raw_rows
        ]
    return render_template('list.html', rows=rows)

@app.route('/msg/<name>')
def show_message(name):
    path = MAILBOX_DIR / name
    if not path.exists():
        abort(404)
    with open(path, 'rb') as f:
        raw = f.read()
    body = html.escape(raw.decode('utf-8', errors='replace'))
    return render_template('message.html', name=name, body=body)

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)


def start_flask_server(host='127.0.0.1', port=8080, mailbox_dir='mailbox'):
    global MAILBOX_DIR
    MAILBOX_DIR = Path(mailbox_dir)
    MAILBOX_DIR.mkdir(parents=True, exist_ok=True)
    app.run(host=host, port=port, debug=False)
