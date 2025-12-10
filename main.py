"""
main.py: Orchestrator that runs all pipeline steps in order.
It imports each pipeline module and calls its run() function.
"""
import importlib

MODULES = [
    "pipeline.ex01_download",
    "pipeline.ex02_parse",
    "pipeline.ex03_dict",
    "pipeline.ex04_csv",
    "pipeline.ex05_json",
    "pipeline.ex06_csv_partial",
    "pipeline.ex07_json_pandas",
    "pipeline.ex08_excel",
    "pipeline.ex09_sql",
    "pipeline.ex10_diagnose",
    "pipeline.ex11_fix_csv",
    "pipeline.ex12_full_pipeline",
]

def run_module(name: str):
    print("\n" + "="*60)
    print(f"➡️  Executando {name} ...")
    print("="*60)
    try:
        mod = importlib.import_module(name)
        if hasattr(mod, "run"):
            mod.run()
        else:
            print(f"⚠️ Módulo {name} não possui função run().")
    except Exception as e:
        print(f"❌ Erro ao executar {name}: {e}")

def main():
    print("\n" + "#"*60)
    print("🚀 Iniciando pipeline completo")
    print("#"*60)
    for m in MODULES:
        run_module(m)
    print("\n" + "#"*60)
    print("🏁 Pipeline finalizado (verifique o sumário acima).")
    print("#"*60)

if __name__ == "__main__":
    main()
