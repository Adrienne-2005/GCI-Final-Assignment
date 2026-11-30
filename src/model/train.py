from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.base import clone

def train_models(preprocessor, X_train, y_train):
    baseline_model = Pipeline(steps = [
        ('preprocessor', clone(preprocessor)),
        ('classifier', LogisticRegression(max_iter = 1000, random_state = 42))
    ])

    xgb_model = Pipeline(
            steps=[
            ('preprocessor', clone(preprocessor)),
            ('classifier', XGBClassifier(n_estimators = 200, learning_rate = 0.05, max_depth = 5, subsample = 0.8, colsample_bytree = 0.8, random_state = 42, eval_metric = 'logloss', n_jobs = 1))
        ]
    )

    print("Training Baseline Model (Logistic Regression)...")
    baseline_model.fit(X_train, y_train)

    print("Training Primary Model (XGBoost)...")
    xgb_model.fit(X_train, y_train)

    return baseline_model, xgb_model