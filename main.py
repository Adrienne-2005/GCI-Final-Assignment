from src.validation.box_plot import plot_boxplot
from src.validation.histogram import plot_histogram
from src.validation.bar_graph import plot_bargraph
from src.validation.scatter_plot import plot_scatterplot
from src.models import models

from utils.utils import load_merged_data
df = load_merged_data()

models(df)
plot_boxplot(df)
plot_histogram(df)
plot_bargraph(df)
plot_scatterplot(df)



