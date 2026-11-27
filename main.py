from src.box_plot import plot_boxplot
from src.histogram import plot_histogram
from src.bar_graph import plot_bargraph
from src.scatter_plot import plot_scatterplot
from src.model.cleanup import cleanup
from src.model.split import split_data
from src.model.preprocess import build_preprocessor

from utils.utils import load_merged_data
df = load_merged_data()

X, y, customer_ids = cleanup(df)
X_train, X_test, y_train, y_test = split_data(X, y)
preprocessor = build_preprocessor(X_train)

plot_boxplot(df)
plot_histogram(df)
plot_bargraph(df)
plot_scatterplot(df)


