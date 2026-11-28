from matplotlib.pyplot import figure, title, savefig, tight_layout, show
from seaborn import heatmap

def plot_heatmap(df):
    correlation_columns = [
    "eqpdays",
    "mou_Mean",
    "totrev",
    "change_mou",
    "avg6mou",
    "churn"
    ]

    correlation_matrix = df[correlation_columns].corr()

    figure(figsize=(10, 8))

    heatmap(correlation_matrix, annot = True, cmap = "coolwarm", fmt = ".2f", linewidths = 0.5)
    title("Correlation Analysis of Selected Features", fontsize = 14, fontweight = "bold")

    tight_layout()
    savefig("result/correlation_heatmap.png")
    show()