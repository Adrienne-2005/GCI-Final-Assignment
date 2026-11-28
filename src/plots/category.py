from matplotlib.pyplot import savefig, tight_layout, show, subplots
from seaborn import set_theme, despine

def plot_category(df):
    categorical_columns = ["hnd_webcap", "refurb_new", "marital", "area", "creditcd"]
    set_theme(style="whitegrid", context="notebook")

    fig, axes = subplots(3, 2, figsize=(14, 11))
    axes = axes.flatten()

    for i, col in enumerate(categorical_columns):
        counts = df[col].fillna("Missing").value_counts(ascending=True)
        ax = counts.plot(kind="barh", ax=axes[i], color="#2b5c8f", width=0.65)
        
        ax.bar_label(ax.containers[0], labels=[f" {v:,} ({v/len(df)*100:.1f}%)" for v in counts.values], fontsize=9)
        ax.set_xlim(0, counts.max() * 1.25)
        ax.set(title=f"Distribution of {col}", xlabel="", ylabel="")
        ax.title.set_weight("bold")
        despine(ax=ax)

    for j in range(len(categorical_columns), len(axes)):
        axes[j].set_visible(False)

    savefig("result/category.png")
    tight_layout()
    show()