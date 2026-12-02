import flet as ft
import flet_webview as fwv

def main(page: ft.Page):
    page.title = "Hizli Matematik"
    page.bgcolor = "#121225"
    page.padding = 0
    page.add(
        fwv.WebView(
            url="https://github.io",
            expand=True,
        )
    )

ft.app(main)
