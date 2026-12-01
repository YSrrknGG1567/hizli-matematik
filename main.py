import flet as ft
try:
    import flet_webview as fwv
    WebView = fwv.WebView
except Exception:
    WebView = ft.WebView

def main(page: ft.Page):
    page.title = "Hizli Matematik"
    page.bgcolor = "#121225"
    page.padding = 0
    page.add(
        WebView(
            url="https://YSrrKnGG1567.github.io/hizli-matematik/",
            expand=True,
        )
    )

ft.run(main)
