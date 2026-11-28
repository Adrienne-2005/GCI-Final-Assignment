from joblib import dump, load

def save_artifacts(xgb_model, filename = "result/data/churn_xgb_pipeline.joblib"):
    dump(xgb_model, filename)
    print(f"Saved trained model pipeline to {filename}")

    return xgb_model