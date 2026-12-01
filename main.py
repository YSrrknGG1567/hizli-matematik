import flet as ft

def main(page: ft.Page):
    page.title = "Hizli Matematik"
    page.bgcolor = "#121225"
    page.padding = 0
    page.add(
        ft.WebView(
            url="https://github.io",
            expand=True,
        )
    )

ft.app(main)
