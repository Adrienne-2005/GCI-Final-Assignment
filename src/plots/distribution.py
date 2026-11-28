from matplotlib.pyplot import figure, title, xlabel, ylabel, axvline, savefig, tight_layout, show
from seaborn import set_theme, barplot, despine

def plot_distribution(df):
    churn_counts = df["churn"].value_counts().sort_index()
    set_theme(style="whitegrid", context="talk")

    figure(figsize=(10, 8))
    graph = barplot(x = ["Retained (0)", "Churned (1)"], y = churn_counts.values, hue = ["Retained (0)", "Churned (1)"], palette = ["#fd7237", "#23a8ef"], width = 0.5, legend = False)
    despine()

    for c in graph.containers:
        graph.bar_label(c, labels=[f"{v:,} ({v/len(df)*100:.1f}%)" for v in c.datavalues], padding = 5, fontweight = "bold")
        
    graph.set_ylim(0, churn_counts.max() * 1.15)

    title("Distribution of Customer Churn", fontweight = "bold")
    xlabel("Customer Status")
    ylabel("Number of Customers")
    tight_layout()

    savefig("result/distribution.png")
    show()