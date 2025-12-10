"""
Ex11: Robust reading of CSV string and safe column operations.
This is the corrected version of the small example from the prompt.
"""
import pandas as pd
import io
from pipeline import data_store

csv_dados = """id,valor,categoria,descricao
1,250,credito,Deposito realizado no app
2,-100,debito,Pagamento de boleto
3,480,credito,Recebimento TED
4,-50,debito,Compra online
5,1020,credito,Salario mensal
6,-200,debito,Supermercado
"""

def run():
    step = "EX11_fix_csv"
    df = None
    try:
        df = pd.read_csv(io.StringIO(csv_dados))
        print("✔ CSV carregado com sucesso (EX11).")
        data_store.set_artifact("ex11_df", df)
        data_store.set_status(step, True, "CSV loaded")
    except Exception as e:
        data_store.set_status(step, False, f"Failed to load CSV: {e}")
        print("❌ Falha ao carregar CSV (EX11):", e)
        return

    # safe mean
    try:
        media_valor = df["valor"].mean()
    except KeyError:
        print("⚠️ Coluna 'valor' não encontrada! Ignorando cálculo.")
    else:
        print("Média da coluna 'valor':", media_valor)
        data_store.set_status(step, True, "Calculated media")

    # safe nonexistent column
    try:
        cnt = df["origem"].value_counts()
    except KeyError:
        print("⚠️ Coluna 'origem' não existe — ignorando.")
    else:
        print("Contagem origem:")
        print(cnt)
