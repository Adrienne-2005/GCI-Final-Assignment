import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from xgboost import XGBClassifier, plot_importance

def plot_histogram(df):
    quantile01, quantile99 = df['change_mou'].quantile([0.01, 0.99])
    plot_df = df[df['change_mou'].between(quantile01, quantile99)].assign(Status = df['churn'].map({0: 'Retained (0)', 1: 'Churned (1)'}))

    sns.set_theme(style="whitegrid")
    plt.figure(figsize = (10, 6))
    palette = {'Retained (0)': '#1a73e8', 'Churned (1)': '#d93025'}
    sns.histplot(
        data = plot_df, 
        x = 'change_mou', 
        hue = 'Status', 
        bins = 50, 
        kde = True, 
        stat = 'density', 
        common_norm = False, 
        palette = palette, 
        alpha = 0.45
    )

    for churn_val, label, color in [(0, 'Retained', '#1a73e8'), (1, 'Churned', '#d93025')]:
        med = df.loc[df['churn'] == churn_val, 'change_mou'].median()
        plt.axvline(
            med, 
            color = color, 
            ls = '-', 
            lw = 1.5, 
            label = f'{label} Median ({med:.1f})'
        )

    plt.title("Percentage change in monthly minutes of use vs previous three month average", fontsize = 15, fontweight = "bold")
    plt.xlabel('Change in Monthly Minutes of Use (change_mou)', fontsize = 11)
    plt.ylabel('Density', fontsize = 11)

    plt.savefig('result/histogram.png')
    plt.tight_layout()
    plt.show()