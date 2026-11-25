from src.box_plot import plot_boxplot
from src.histogram import plot_histogram
from src.bar_graph import plot_bargraph

from utils.utils import load_merged_data

df = load_merged_data()

plot_boxplot(df)
plot_histogram(df)
plot_bargraph(df)