def build_features(df):
    """
    Tạo đặc trưng cho bài toán trả hàng TMĐT.
    """
    if "Quantity" in df.columns and "Returned" in df.columns:
        df["ReturnRate"] = df["Returned"] / (df["Quantity"] + 1e-5)
    if "UnitPrice" in df.columns:
        df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    if "CustomerID" in df.columns:
        rfm = df.groupby("CustomerID").agg({
            "OrderID":"nunique",
            "Returned":"mean",
            "Revenue":"sum"
        }).rename(columns={"OrderID":"Frequency","Returned":"ReturnRatio","Revenue":"Monetary"})
        df = df.merge(rfm, on="CustomerID", how="left")
    print("✅ Features built:", df.shape)
    return df