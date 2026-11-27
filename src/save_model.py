import joblib

def save_artifacts(xgb_model, filename = "result/churn_xgb_pipeline.joblib"):
    joblib.dump(xgb_model, filename)
    print(f"Saved trained model pipeline to {filename}")