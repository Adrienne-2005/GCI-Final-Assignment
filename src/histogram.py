import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from xgboost import XGBClassifier, plot_importance

def plot_histogram(df):
    data_mean = df['change_mou'].mean()

    plt.figure(figsize=(8, 8))
    sns.set_theme(style="whitegrid")
    sns.histplot(data = df, x = 'change_mou', bins = 20, kde = True, color = "blue")
    plt.axvline(
        data_mean,
        color = "red",
        linestyle="-",
        linewidth=2,
        label=f"Average: {data_mean:.2f}",
    )

    plt.title("Percentage change in monthly minutes of use vs previous three month average")
    plt.xlabel('Change in Monthly Minutes of Use (change_mou)', fontsize = 11)
    plt.ylabel('Density', fontsize = 11)
    plt.legend()
    plt.savefig('result/histogram.png')
    plt.show()