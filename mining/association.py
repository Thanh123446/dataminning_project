from mlxtend.frequent_patterns import apriori, association_rules
import pandas as pd

def mine_rules(df, min_support=0.05, min_conf=0.3):
    """
    Khai phá luật kết hợp trên Category/Promotion/Returned.
    """
    basket = pd.get_dummies(df[["Category","Promotion","Returned"]].astype(str))
    freq = apriori(basket, min_support=min_support, use_colnames=True)
    rules = association_rules(freq, metric="lift", min_threshold=1.0)
    rules = rules[rules["confidence"] >= min_conf]
    print("✅ Rules mined:", rules.shape)
    return rules