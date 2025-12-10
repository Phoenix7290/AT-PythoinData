"""
Ex05: Export dicionario_final to JSON and re-open it to validate.
Stores 'json_path' and 'df_json' (pandas DataFrame form).
"""
import json
import os
import pandas as pd
from pipeline import data_store

OUTPUT = "dados_scraping.json"

def run():
    step = "EX05_json"
    dicionario_final = data_store.get_artifact("dicionario_final")
    if not dicionario_final:
        msg = "dicionario_final not found; run EX03 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    try:
        with open(OUTPUT, "w", encoding="utf-8") as f:
            json.dump(dicionario_final, f, ensure_ascii=False, indent=2)

        # Re-open and load to pandas
        df = pd.read_json(OUTPUT)
        data_store.set_artifact("json_path", os.path.abspath(OUTPUT))
        data_store.set_artifact("df_json", df)
        data_store.set_status(step, True, f"JSON saved and loaded: {OUTPUT}")
        print("✔ JSON salvo em", OUTPUT)
        print("✔ JSON carregado como DataFrame com shape", df.shape)
    except Exception as e:
        msg = f"Failed to write/read JSON: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
