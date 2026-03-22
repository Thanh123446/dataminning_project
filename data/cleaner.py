def clean_data(df):
    """
    Tiền xử lý: loại bỏ NA, outlier, chuẩn hóa.
    """
    df = df.dropna()
    if "Quantity" in df.columns:
        df = df[df["Quantity"] >= 0]
    if "UnitPrice" in df.columns:
        df = df[df["UnitPrice"] >= 0]
    print("✅ Cleaned data:", df.shape)
    return df