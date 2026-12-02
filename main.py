import os
import threading
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import flet as ft
import flet_webview as fwv

def main(page: ft.Page):
    page.title = "Hizli Matematik"
    page.bgcolor = "#121225"
    page.padding = 0
    klasor = os.path.dirname(os.path.abspath(__file__))
    html_yolu = os.path.join(klasor, "index.html")
    if not os.path.exists(html_yolu):
        raw = "https://githubusercontent.com"
        urllib.request.urlretrieve(raw, html_yolu)
    os.chdir(klasor)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    page.add(fwv.WebView(url=f"http://127.0.0.1:{port}/index.html", expand=True))

ft.app(main)
