"""
Ex01: Download HTML page and save to disk.
Uses requests with a browser user-agent to avoid 403s.
Stores 'page_path' and raw HTML in data_store.artifacts.
"""
import os
import requests
from pipeline import data_store

URL = "https://en.wikipedia.org/wiki/List_of_most-played_mobile_games_by_player_count"
OUTPUT = "pagina_original.html"

def run():
    step = "EX01_download"
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
        }
        print("Baixando página:", URL)
        resp = requests.get(URL, headers=headers, timeout=15)
        resp.raise_for_status()
        html = resp.content

        with open(OUTPUT, "wb") as f:
            f.write(html)

        data_store.set_artifact("page_path", os.path.abspath(OUTPUT))
        data_store.set_artifact("page_html", html)
        data_store.set_status(step, True, f"Saved {OUTPUT}")
        print("✔ Página salva em", OUTPUT)

    except requests.exceptions.RequestException as e:
        msg = f"HTTP/Network error: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
    except Exception as e:
        msg = f"Unexpected error: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
