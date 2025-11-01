#!/usr/bin/env python3
import asyncio
import argparse
from smtp_server import SMTPServer

async def main(args):
    smtp = SMTPServer(host=args.smtp_host, port=args.smtp_port, mailbox_dir=args.mailbox)
    await smtp.start()
    print(f"SMTP server listening on {args.smtp_host}:{args.smtp_port}")
    print(f"Web viewer available at http://{args.http_host}:{args.http_port}/")
    # Start Flask web server in a background thread
    from web_viewer import start_flask_server
    import threading
    flask_thread = threading.Thread(target=start_flask_server, args=(args.http_host, args.http_port, args.mailbox), daemon=True)
    flask_thread.start()
    # Keep asyncio loop alive
    try:
        while True:
            await asyncio.sleep(3600)
    except KeyboardInterrupt:
        print('Shutting down...')
        await smtp.stop()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run local SMTP + HTTP mailbox viewer')
    parser.add_argument('--smtp-host', default='127.0.0.1', help='SMTP bind host (default 127.0.0.1)')
    parser.add_argument('--smtp-port', type=int, default=2525, help='SMTP port (default 2525)')
    parser.add_argument('--http-host', default='127.0.0.1', help='HTTP bind host (default 127.0.0.1)')
    parser.add_argument('--http-port', type=int, default=8080, help='HTTP port (default 8080)')
    parser.add_argument('--mailbox', default='mailbox', help='Mailbox directory (default mailbox/)')

    args = parser.parse_args()
    try:
        asyncio.run(main(args))
    except Exception as e:
        print('Error:', e)
