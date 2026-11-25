import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from xgboost import XGBClassifier, plot_importance

def plot_bargraph(df):
    labels = {
        'Missing': 'Legacy / Missing\n(No Web Cap)',
        'WC': 'Web Capable\n(WC)',
        'WCMB': 'Web & Messaging\n(WCMB)',
        'UNKW': 'Unknown Code\n(UNKW)'
    }
    order = list(labels.values())

    data = (
        df.assign(webcap = df['hnd_webcap'].fillna('Missing').map(labels), 
        condition = df['refurb_new'].map({'N': 'New (N)', 'R': 'Refurbished (R)'})).dropna(subset=['condition']).groupby(['webcap', 'condition'], 
        as_index = False).agg(count = ('churn', 'count'), 
        churn_pct = ('churn', lambda x: x.mean() * 100))
    )

    plt.figure(figsize=(8, 8))
    sns.set_style("whitegrid")
    bar_graph = sns.barplot(
        data = data, 
        x = 'webcap', 
        y = 'churn_pct', 
        hue = 'condition', 
        order = order, 
        palette = ['#2b5c8f', '#d95f02'], edgecolor='black'
    )

    average = df['churn'].mean() * 100
    bar_graph.axhline(average, color = '#444444', ls = '--', label = f'Overall Average Churn ({average:.1f}%)')

    for container, status in zip(bar_graph.containers, ['New (N)', 'Refurbished (R)']):
        sub = data[data['condition'] == status].set_index('webcap').reindex(order)

        for bar, (_, r) in zip(container, sub.iterrows()):
            bar_graph.annotate(
                f"{r['churn_pct']:.1f}%\n(n={int(r['count']):,})",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext = (0, 5), 
                textcoords="offset points",
                ha = 'center', 
                fontsize = 9, 
                fontweight = 'bold'
            )

    bar_graph.set(
        title = 'Customer Churn Rate by Handset Web Capability & Condition',
        xlabel = 'Handset Web Capability (hnd_webcap)',
        ylabel = 'Churn Rate (%)',
        ylim = (0, 72)
    )
    bar_graph.legend(title = 'Handset Condition (refurb_new)', loc = 'upper right')

    plt.savefig("result/bar_graph.png")
    plt.tight_layout()
    plt.show()