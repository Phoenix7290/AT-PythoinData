"""
Ex09: Create SQLite DB, write DataFrame to SQL, run a simple query.
Persists to file 'pipeline.db'.
"""
import pandas as pd
from sqlalchemy import create_engine
from pipeline import data_store

DB = "pipeline.db"
TABLE = "tabela_scraping"

def run():
    step = "EX09_sql"
    csv_path = data_store.get_artifact("csv_path")
    # prefer df_partial or df_filtered or df_json
    df = data_store.get_artifact("df_partial") or data_store.get_artifact("df_filtered") or data_store.get_artifact("df_json")

    if df is None:
        # fallback: try to read CSV file directly
        if csv_path:
            try:
                df = pd.read_csv(csv_path)
                print("⚠️ Nenhum DataFrame em memória; carreguei CSV diretamente.")
            except Exception as e:
                data_store.set_status(step, False, f"Unable to read CSV: {e}")
                print("❌", e)
                return
        else:
            msg = "No DataFrame or CSV available to write to SQL; run EX04/EX06/EX07 first."
            data_store.set_status(step, False, msg)
            print("❌", msg)
            return

    try:
        engine = create_engine(f"sqlite:///{DB}")
        with engine.connect() as conn:
            df.to_sql(TABLE, con=conn, if_exists="replace", index=False)
            print(f"✔ Dados gravados em {DB} tabela {TABLE}")

            # Query first 5 rows
            resultado = conn.execute(f"SELECT * FROM {TABLE} LIMIT 5;")
            rows = resultado.fetchall()
            if rows:
                print("Resultado da consulta (até 5 rows):")
                for r in rows:
                    print(r)
            else:
                print("Consulta retornou 0 linhas.")
        data_store.set_artifact("db_path", DB)
        data_store.set_status(step, True, f"Wrote {len(df)} rows to {TABLE} in {DB}")

    except Exception as e:
        msg = f"SQL error: {e}"
        data_store.set_status(step, False, msg)
        print("❌", msg)
