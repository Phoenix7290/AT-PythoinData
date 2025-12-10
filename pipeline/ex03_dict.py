"""
Ex03: Build dictionary indexed by a chosen column and detect duplicates.
Stores 'dicionario_final' and 'duplicates'.
"""
from pipeline import data_store
from collections import Counter

def choose_key(headers, linhas):
    # prefer common id-like names
    candidates = ["id", "ID", "name", "Name", "Title", "title"]
    for c in candidates:
        if c in headers:
            return c
    # otherwise, if 'id' in values
    # fallback to first header
    if headers:
        return headers[0]
    # last resort: use col_0
    return "col_0"

def run():
    step = "EX03_dict"
    linhas = data_store.get_artifact("linhas")
    headers = data_store.get_artifact("table_headers") or []
    if not linhas:
        msg = "No 'linhas' found; run EX02 first."
        data_store.set_status(step, False, msg)
        print("❌", msg)
        return

    # pick a key
    key_col = choose_key(headers, linhas)
    print("Chave escolhida para index:", key_col)

    dicionario_final = {}
    key_values = []
    for item in linhas:
        val = item.get(key_col)
        if val is None:
            # skip or create composite key - here skip
            continue
        key_values.append(val)
        # if duplicate key we keep first, but we could store list
        if val not in dicionario_final:
            dicionario_final[val] = item
        else:
            # if duplicate, append suffix to keep uniqueness
            suffix = 1
            new_key = f"{val}__dup{suffix}"
            while new_key in dicionario_final:
                suffix += 1
                new_key = f"{val}__dup{suffix}"
            dicionario_final[new_key] = item

    unique_values = set(key_values)
    counts = Counter(key_values)
    duplicates = [k for k, cnt in counts.items() if cnt > 1]

    data_store.set_artifact("dicionario_final", dicionario_final)
    data_store.set_artifact("dict_key_col", key_col)
    data_store.set_artifact("duplicates", duplicates)
    data_store.set_status(step, True, f"Built dict with {len(dicionario_final)} entries; {len(duplicates)} duplicates")
    print(f"✔ Dicionário construído: {len(dicionario_final)} entradas, {len(duplicates)} duplicatas")
