import os
import urllib.request
import flet as ft
import flet_webview as fwv

def main(page: ft.Page):
    page.title = "Hizli Matematik"
    page.bgcolor = "#121225"
    page.padding = 0
    html_yolu = os.path.join(os.path.dirname(__file__), "index.html")
    if os.path.exists(html_yolu):
        with open(html_yolu, "r", encoding="utf-8") as f:
            icerik = f.read()
    else:
        raw = "https://githubusercontent.com"
        icerik = urllib.request.urlopen(raw).read().decode("utf-8")
    page.add(fwv.WebView(url="about:blank", html=icerik, expand=True))

ft.app(main)
