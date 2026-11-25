import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from xgboost import XGBClassifier, plot_importance

def plot_boxplot(df):
    data_median = df.groupby("churn")["eqpdays"].median().loc[[0, 1]]

    plt.figure(figsize = (8, 8))
    sns.set_theme(style = "whitegrid")
    box_plot = sns.boxplot(data = df, x = "churn", y = "eqpdays")
    box_plot.set_xticklabels(["Retained (Churn = 0)", "Churned (Churn = 1)"])

    for x_center, median in enumerate(data_median):
        box_plot.text(
            x = x_center,
            y = median,
            s = f"Median\n{median:.0f}",
            ha = "center",
            va = "center",
            color = "white",
            fontweight = "bold",
            bbox = dict(boxstyle = "round, pad=0.3", facecolor = "#222222", edgecolor = "none"),
        )

    plt.title("Distribution of Equipment Age (eqpdays) by Churn Status", fontsize = 15, fontweight = "bold")
    plt.xlabel("This plot proves that churn spikes drastically as devices age past 1 year", fontsize = 11)
    plt.ylabel("Equipment Age (eqpdays)")
    plt.grid(axis = "y", linestyle = "-", alpha = 0.5)
    
    plt.savefig("result/boxplot.png")
    plt.tight_layout()
    plt.show()