import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

from xgboost import XGBClassifier, plot_importance

pd.set_option("display.max_columns", 120)

client = pd.read_csv("data/Client.csv")
record = pd.read_csv("data/Record.csv")
df = pd.merge(client, record, on='Customer_ID', how='inner')

plt.figure(figsize=(10,8))
groups = {key: value['eqpdays'].dropna() for key, value in df.groupby('churn')}
churn_0, churn_1 = groups[0], groups[1]

# box_plot = [client['eqpdays'].dropna(), record['churn'].dropna()]

plt.boxplot([churn_0, churn_1], tick_labels=['Retained (Churn = 0)', 'Churned (Churn = 1)'], patch_artist=True)
plt.title('Distribution of Equipment Age (eqpdays) by Churn Status')
plt.grid(axis='y', linestyle='-', alpha=0.5)
plt.ylabel('Equipment (eqpdays)')
plt.savefig('result/boxplot_eqpdays.png')


#%%
plt.show()
