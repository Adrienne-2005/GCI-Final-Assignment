from numpy import number, isinf

def cleanup(df):
    df = df.copy()
    df['usage_trend_ratio'] = df['mou_Mean'] / df['avg6mou'].replace(0, float('nan'))
    df['overage_share'] = df['ovrrev_Mean'] / df['rev_Mean'].replace(0, float('nan'))
    df['drop_rate'] = df['drop_blk_Mean'] / df['attempt_Mean'].replace(0, float('nan'))

    assert df['churn'].notna().all(), "Missing target values detected!"
    assert df['churn'].isin([0, 1]).all(), "Invalid churn values detected!"

    assert 'churn' in df.columns
    assert 'Customer_ID' in df.columns

    y = df['churn'].astype(int)
    X = df.drop(columns=['churn', 'Customer_ID'])

    customer_ids = df['Customer_ID'].copy()

    print(f"Feature matrix X shape: {X.shape}")
    print(f"Target vector y shape:  {y.shape}")

    return X, y, customer_ids



