from sklearn.model_selection import train_test_split

def split_data(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print(f"X_train shape: {X_train.shape} | y_train churn rate: {y_train.mean():.4f}")
    print(f"X_test shape:  {X_test.shape} | y_test churn rate:  {y_test.mean():.4f}")

    return X_train, X_test, y_train, y_test