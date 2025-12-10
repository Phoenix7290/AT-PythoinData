"""
Ex04: Export dicionario_final to CSV using csv module.
Stores 'csv_path'.
"""
import csv
import os
from pipeline import data_store

OUTPUT = "dados_scraping.csv"

def run():
    step = "EX04_csv"
    dicionario_final = data_store.get_artifact("dicionario_final")
    if not dicionario_final:
        msg = "dicionario_final not found; run EX03 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    try:
        # get header keys from first value
        first_val = next(iter(dicionario_final.values()))
        if not isinstance(first_val, dict):
            raise ValueError("Expected dict values inside dicionario_final")

        chaves = list(first_val.keys())

        with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(chaves)
            for entry in dicionario_final.values():
                writer.writerow([entry.get(k, "") for k in chaves])

        data_store.set_artifact("csv_path", os.path.abspath(OUTPUT))
        data_store.set_status(step, True, f"CSV saved: {OUTPUT}")
        print("✔ CSV salvo em", OUTPUT)
    except Exception as e:
        msg = f"Failed to write CSV: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
