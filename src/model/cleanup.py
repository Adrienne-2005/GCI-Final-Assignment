import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report, RocCurveDisplay
)

def cleanup(df):
    customer_ids = df['Customer_ID'].copy()

    df['usage_trend_ratio'] = df['mou_Mean'] / (df['avg6mou'].clip(lower=0) + 1)
    df['overage_share'] = df['ovrrev_Mean'] / (df['rev_Mean'].clip(lower=0) + 1)
    df['drop_rate'] = df['drop_blk_Mean'] / (df['attempt_Mean'].clip(lower=0) + 1)

    y = df['churn'].astype(int)
    X = df.drop(columns=['churn', 'Customer_ID'])

    assert not np.isinf(X.select_dtypes(include=[np.number])).values.any(), "Infinite values detected in X!"

    print(f"Feature matrix X shape: {X.shape}")
    print(f"Target vector y shape:  {y.shape}")

    return X, y, customer_ids



