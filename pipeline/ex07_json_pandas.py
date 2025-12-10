"""
Ex07: Load JSON into pandas DataFrame, rename columns to snake_case and filter.
Reads df_json from data_store and writes df_filtered back.
"""
import pandas as pd
import re
from pipeline import data_store

def snake_case(s: str) -> str:
    s = re.sub(r"\s+", "_", s.strip())
    s = re.sub(r"[^\w_]", "", s)
    return s.lower()

def run():
    step = "EX07_json_pandas"
    df = data_store.get_artifact("df_json")
    if df is None:
        msg = "df_json not found; run EX05 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    try:
        original_cols = df.columns.tolist()
        rename_map = {c: snake_case(c) for c in original_cols}
        df = df.rename(columns=rename_map)
        print("Colunas renomeadas:", list(df.columns))

        # choose filter column: prefer 'categoria' or the first column
        filter_col = None
        for cand in ["categoria", "category", "tipo", "type"]:
            if cand in df.columns:
                filter_col = cand
                break
        if filter_col is None:
            filter_col = df.columns[0]

        # Build a filter: if it's object, filter by first value; if numeric, top 10%
        if pd.api.types.is_numeric_dtype(df[filter_col]):
            thresh = df[filter_col].quantile(0.9)
            df_filtered = df[df[filter_col] >= thresh]
        else:
            # choose most common value
            val = df[filter_col].iloc[0]
            df_filtered = df[df[filter_col] == val]

        data_store.set_artifact("df_filtered", df_filtered)
        data_store.set_status(step, True, f"Filtered DataFrame shape: {df_filtered.shape}")
        print("✔ DataFrame filtrado com shape", df_filtered.shape)

    except Exception as e:
        msg = f"Error manipulating JSON DataFrame: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
