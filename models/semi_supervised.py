from sklearn.semi_supervised import LabelSpreading
from sklearn.model_selection import train_test_split

def semi_supervised_train(df, features, target="Returned", labeled_fraction=0.1):
    """
    Giả lập thiếu nhãn: chỉ giữ lại một phần nhãn, phần còn lại coi là -1.
    """
    X = df[features].dropna()
    y = df.loc[X.index, target]

    # Giữ lại p% nhãn
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    n_labeled = int(len(y_train) * labeled_fraction)
    y_semi = [-1]*len(y_train)
    y_semi[:n_labeled] = y_train[:n_labeled]

    model = LabelSpreading()
    model.fit(X_train, y_semi)
    y_pred = model.predict(X_test)

    print("✅ Semi-supervised done.")
    return model