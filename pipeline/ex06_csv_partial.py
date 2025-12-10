"""
Ex06: Load CSV partially with pandas (usecols). Sort by a chosen column.
Reads 'csv_path' from data_store.
Stores 'df_partial'.
"""
import pandas as pd
from pipeline import data_store

def run():
    step = "EX06_csv_partial"
    csv_path = data_store.get_artifact("csv_path")
    if not csv_path:
        msg = "CSV not found; run EX04 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    try:
        # inspect columns first
        cols = pd.read_csv(csv_path, nrows=0).columns.tolist()
        print("Colunas no CSV:", cols)
        # pick up to 3 columns to load, prefer common ones
        preferred = ["id", "ID", "valor", "value", "name", "Name"]
        usecols = []
        for p in preferred:
            if p in cols:
                usecols.append(p)
            if len(usecols) >= 2:
                break
        if not usecols:
            # fallback to first two
            usecols = cols[:2]

        df = pd.read_csv(csv_path, usecols=usecols)
        print("Primeiras linhas (parciais):")
        print(df.head())

        # sort by first chosen column if sortable
        sort_col = usecols[0]
        try:
            df_sorted = df.sort_values(by=sort_col)
            print(f"\nDataFrame ordenado por {sort_col}:")
            print(df_sorted.head())
        except Exception:
            df_sorted = df
            print(f"Atenção: não foi possível ordenar por {sort_col}.")

        data_store.set_artifact("df_partial", df_sorted)
        data_store.set_status(step, True, f"Loaded partial CSV with columns {usecols}")
    except Exception as e:
        msg = f"Failed to load partial CSV: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
