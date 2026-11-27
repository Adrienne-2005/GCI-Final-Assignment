from numpy import number, isinf

def cleanup(df):
    customer_ids = df['Customer_ID'].copy()

    df['usage_trend_ratio'] = df['mou_Mean'] / (df['avg6mou'].clip(lower=0) + 1)
    df['overage_share'] = df['ovrrev_Mean'] / (df['rev_Mean'].clip(lower=0) + 1)
    df['drop_rate'] = df['drop_blk_Mean'] / (df['attempt_Mean'].clip(lower=0) + 1)

    y = df['churn'].astype(int)
    X = df.drop(columns=['churn', 'Customer_ID'])

    assert not isinf(X.select_dtypes(include=[number])).values.any(), "Infinite values detected in X!"

    print(f"Feature matrix X shape: {X.shape}")
    print(f"Target vector y shape:  {y.shape}")

    return X, y, customer_ids



