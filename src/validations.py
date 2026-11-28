def plotss(df):
    from .plots.box_plot import plot_boxplot
    from .plots.histogram import plot_histogram
    from .plots.bar_graph import plot_bargraph
    from .plots.scatter_plot import plot_scatterplot

    plot_boxplot(df)
    plot_histogram(df)
    plot_bargraph(df)
    plot_scatterplot(df)

