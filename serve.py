#!/usr/bin/env python3
"""ベンチマーク用のローカルサーバー。

CPUモードのマルチスレッド化には SharedArrayBuffer が必要で、それには
Cross-Origin-Opener-Policy / Cross-Origin-Embedder-Policy ヘッダーが要る。
python3 -m http.server ではこれが付かないので、このスクリプトで配信する。

使い方: python3 serve.py [port]   （既定 8000）
"""
import functools
import http.server
import os
import sys


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    root = os.path.dirname(os.path.abspath(__file__))
    handler = functools.partial(Handler, directory=root)
    with http.server.ThreadingHTTPServer(("", port), handler) as httpd:
        print(f"http://localhost:{port}/ で配信中（Ctrl+C で停止）", flush=True)
        httpd.serve_forever()


if __name__ == "__main__":
    main()
