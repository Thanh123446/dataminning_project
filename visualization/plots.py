import matplotlib.pyplot as plt

def plot_top_rules(rules, path="outputs/figures/top_rules.png"):
    top10 = rules.sort_values("lift", ascending=False).head(10)
    plt.figure(figsize=(10,5))
    plt.bar(range(len(top10)), top10["lift"])
    plt.xticks(range(len(top10)), top10.index, rotation=45)
    plt.title("Top-10 Rules (Lift)")
    plt.tight_layout()
    plt.savefig(path)
    plt.close()