"""
Ex12: Final robust pipeline that attempts DB connection, writes table, queries,
and prints a final report summarizing all statuses.
This module mostly aggregates previous steps and ensures graceful failure.
"""
from pipeline import data_store
from sqlalchemy import create_engine
import pandas as pd

DB = "pipeline_final.db"
TABLE = "tabela_dados_final"

def run():
    step = "EX12_full_pipeline"

    # Use DataFrame from ex11 if exists, else df_filtered, else try to read CSV
    df = data_store.get_artifact("ex11_df") or data_store.get_artifact("df_filtered") or None
    if df is None:
        csv_path = data_store.get_artifact("csv_path")
        if csv_path:
            try:
                df = pd.read_csv(csv_path)
                print("Carregado CSV diretamente para EX12.")
            except Exception as e:
                data_store.set_status(step, False, f"No data available: {e}")
                print("❌ Sem dados para persistir:", e)
                df = None

    if df is None:
        data_store.set_status(step, False, "No DataFrame available to write to DB.")
        print("❌ EX12: nenhum DataFrame para gravar.")
    else:
        # Try connect and write
        try:
            engine = create_engine(f"sqlite:///{DB}")
            with engine.connect() as conn:
                try:
                    df.to_sql(TABLE, conn, if_exists="replace", index=False)
                    print(f"✔ Dados gravados em {DB} tabela {TABLE}")
                    data_store.set_status(step, True, f"Wrote {len(df)} rows to DB")
                except Exception as e:
                    data_store.set_status(step, False, f"Failed to write table: {e}")
                    print("❌ Falha ao gravar tabela:", e)

                # Try query
                try:
                    result = conn.execute(f"SELECT COUNT(*) FROM {TABLE};")
                    count = result.scalar()
                    print(f"✔ Consulta executada, total rows in {TABLE}: {count}")
                except Exception as e:
                    print("❌ Erro ao consultar tabela:", e)

        except Exception as e:
            data_store.set_status(step, False, f"DB connection failed: {e}")
            print("❌ Falha na conexão DB:", e)

    # Print final overall status summary
    print("\n===== Status Summary =====")
    summary = data_store.summary()
    for k, v in summary.items():
        ok = v.get("ok")
        msg = v.get("message")
        print(f"{k}: {'OK' if ok else 'FAILED'} - {msg}")
