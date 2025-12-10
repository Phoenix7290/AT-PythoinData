"""
Ex02: Parse the first HTML table from saved page and extract list of dicts (linhas).
Stores 'linhas' artifact.
"""
from bs4 import BeautifulSoup
from pipeline import data_store

def run():
    step = "EX02_parse"
    page_path = data_store.get_artifact("page_path")
    if not page_path:
        msg = "No page_path found; run EX01 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    try:
        with open(page_path, "r", encoding="utf-8") as f:
            html = f.read()

        soup = BeautifulSoup(html, "lxml")
        tabela = soup.find("table")
        if tabela is None:
            msg = "Nenhuma tabela encontrada na página."
            data_store.set_status(step, False, msg)
            print("❌", msg)
            return

        # Extract headers
        headers = [th.get_text(strip=True) for th in tabela.find_all("th")]
        if not headers:
            # some tables use the first row as headers
            first_tr = tabela.find("tr")
            headers = [td.get_text(strip=True) for td in first_tr.find_all(["th","td"])]

        linhas = []
        for tr in tabela.find_all("tr")[1:]:
            cols = [td.get_text(strip=True) for td in tr.find_all("td")]
            if cols:
                # If headers length matches cols, zip, else create numbered keys
                if len(headers) == len(cols) and len(headers) > 0:
                    linhas.append(dict(zip(headers, cols)))
                else:
                    # fallback keys
                    fallback = {f"col_{i}": v for i, v in enumerate(cols)}
                    linhas.append(fallback)

        if not linhas:
            msg = "Tabela encontrada, mas sem linhas de dados."
            data_store.set_status(step, False, msg)
            print("❌", msg)
            return

        data_store.set_artifact("linhas", linhas)
        data_store.set_artifact("table_headers", headers)
        data_store.set_status(step, True, f"Extracted {len(linhas)} rows and {len(headers)} headers")
        print(f"✔ Tabela extraída: {len(linhas)} linhas, {len(headers)} colunas")

    except FileNotFoundError:
        msg = f"File not found: {page_path}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
    except Exception as e:
        msg = f"Unexpected error parsing HTML: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
