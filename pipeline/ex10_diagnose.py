"""
Ex10: Diagnosis of original broken script (non-destructive).
This module prints a human-friendly diagnosis that mirrors what the
student would have found in exercise 10.
"""
from pipeline import data_store

def run():
    step = "EX10_diagnose"
    messages = [
        "1) pd.read_csv(csv_dados) - the original code passed a raw CSV string to pd.read_csv"
        " which attempts to interpret it as a filename, causing FileNotFoundError.",
        "2) Accessing df before successful read can raise UnboundLocalError.",
        "3) Accessing non-existent column df['origem'] raises KeyError.",
        "4) Attempt to write df.to_sql when df is missing raises errors.",
        "5) Querying a non-created SQL table will raise OperationalError 'no such table'.",
        "Recommendation: use io.StringIO to read CSV strings; add try/except; check for df existence before operations; catch SQL exceptions; and always close connections."
    ]
    for m in messages:
        print(m)
    data_store.set_status(step, True, "Diagnostic messages printed.")
