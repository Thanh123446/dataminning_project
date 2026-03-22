import pandas as pd

def save_report(metrics: dict, path="outputs/tables/report.csv"):
    df = pd.DataFrame([metrics])
    df.to_csv(path, index=False)
    print("✅ Report saved:", path)