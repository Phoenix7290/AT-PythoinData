"""
Ex08: Write df_filtered (or df_json) to Excel for moderators.
"""
from pipeline import data_store

def run():
    step = "EX08_excel"
    df = data_store.get_artifact("df_filtered") or data_store.get_artifact("df_json")
    if df is None:
        msg = "No DataFrame to save as Excel; run EX05/EX07 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    try:
        out = "relatorio_final.xlsx"
        df.to_excel(out, index=False)
        data_store.set_artifact("excel_path", out)
        data_store.set_status(step, True, f"Excel saved: {out}")
        print("✔ Excel salvo:", out)
    except Exception as e:
        msg = f"Failed to write Excel: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
