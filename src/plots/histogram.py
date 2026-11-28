from matplotlib.pyplot import figure, title, xlabel, ylabel, axvline, savefig, tight_layout, show, legend
from seaborn import set_theme, histplot
from matplotlib.patches import Patch

def plot_histogram(df):
    df = df.dropna(subset = ["change_mou", "churn"]).copy()
    quantile01, quantile99 = df["change_mou"].quantile([0.01, 0.99])
    plot_df = df[df["change_mou"].between(quantile01, quantile99)].assign(Status = df["churn"].map({0: "Retained (0)", 1: "Churned (1)"}))
    print(plot_df)

    figure(figsize = (10, 8))
    set_theme(style="whitegrid")
    palette = {"Retained (0)": "#1a73e8", "Churned (1)": "#d93025"}
    histplot(data = plot_df, x = "change_mou", hue = "Status", bins = 50, kde = True, stat = "density", common_norm = False, palette = palette, alpha = 0.45)

    for churn_val, label, color in [(0, "Retained", "#1a73e8"), (1, "Churned", "#d93025")]:
        med = df.loc[df["churn"] == churn_val, "change_mou"].median()
        axvline(med, color = color, ls = "-", lw = 1.5, label = f"{label} Median ({med:.1f})")

    title("Percentage change in monthly minutes of use vs previous three month average", fontsize = 15, fontweight = "bold")
    xlabel("Change in Monthly Minutes of Use (change_mou)", fontsize = 11)
    ylabel("Density", fontsize = 11)

    legends = [
        Patch(facecolor="#1a73e8", alpha = 0.45, label="Retained (0)"),
        Patch(facecolor="#d93025",alpha = 0.45, label="Churned (1)")
    ]
    legend(handles = legends, title = "Status", loc = "upper right")

    savefig("result/histogram.png")
    tight_layout()
    show()