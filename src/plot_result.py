def plots(df):
    from .plots.box_plot import plot_boxplot
    from .plots.histogram import plot_histogram
    from .plots.bar_graph import plot_bargraph
    from .plots.scatter_plot import plot_scatterplot
    from .plots.category import plot_category
    from .plots.distribution import plot_distribution
    from .plots.heatmap import plot_heatmap

    plot_boxplot(df)
    plot_histogram(df)
    plot_bargraph(df)
    plot_scatterplot(df)
    plot_category(df)
    plot_distribution(df)
    plot_heatmap(df)

