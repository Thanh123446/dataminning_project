import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    """
    Đọc dữ liệu TMĐT từ file CSV.
    """
    df = pd.read_csv(path)
    print("✅ Loaded data:", df.shape)
    return df