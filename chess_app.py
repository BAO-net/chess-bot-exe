import os
import sys
import webview


def resource_path(filename):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, filename)


if __name__ == "__main__":
    html_path = resource_path("chess_bot_desktop.html")
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    webview.create_window(
        "Шахматы с ботом",
        html=html_content,
        width=500,
        height=840,
        min_size=(400, 680),
        background_color="#0b0f14",
    )
    webview.start()
