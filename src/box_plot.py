from matplotlib.pyplot import figure, title, xlabel, ylabel, grid, legend, savefig, tight_layout, show
from matplotlib.patches import Patch
from seaborn import set_theme, boxplot

def plot_boxplot(df):
    df = df.dropna(subset = ["churn", "eqpdays"])
    data_median = df.groupby("churn")["eqpdays"].median().loc[[0, 1]]

    figure(figsize = (10, 8))
    set_theme(style = "whitegrid")
    box_plot = boxplot(data = df, x = "churn", y = "eqpdays", hue="churn", palette={0: '#4c72b0', 1: '#c44e52'}, legend=False)
    box_plot.set_xticks([0, 1], labels=["Retained (Churn = 0)", "Churned (Churn = 1)"])

    for x_center, median in enumerate(data_median):
        box_plot.text(x = x_center, y = median, s = f"Median\n{median:.0f}", ha = "center", va = "center", color = "white", fontweight = "bold",
            bbox = dict(boxstyle = "round, pad=0.3", facecolor = "#222222", edgecolor = "none"),
        )

    title("Distribution of Equipment Age (eqpdays) by Churn Status", fontsize = 15, fontweight = "bold")
    xlabel("This plot proves that churn spikes drastically as devices age past 1 year", fontsize = 11)
    ylabel("Equipment Age (eqpdays)")
    grid(axis = "y", linestyle = "-", alpha = 0.5)

    legends = [
        Patch(facecolor='#4c72b0', label='Retained (Churn = 0)'),
        Patch(facecolor='#c44e52', label='Churned (Churn = 1)'),
    ]
    legend(handles = legends, title = "Status", loc = "upper right")
    
    savefig("result/boxplot.png")
    tight_layout()
    show()