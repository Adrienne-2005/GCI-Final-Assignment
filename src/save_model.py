from pathlib import Path
from joblib import dump, load
from numpy import allclose


def save_artifacts(xgb_model, X_verify, filename="result/data/churn_xgb_pipeline.joblib"):
    project_root = Path(__file__).resolve().parents[1]
    model_path = project_root / filename
    model_path.parent.mkdir(parents=True, exist_ok=True)
    dump(xgb_model, model_path)
    saved_model = load(model_path)
    original_probabilities = (xgb_model.predict_proba(X_verify)[:, 1])
    saved_probabilities = (saved_model.predict_proba(X_verify)[:, 1])

    assert allclose(original_probabilities, saved_probabilities, rtol=0, atol=1e-12 )
    assert saved_probabilities.shape == (len(X_verify),)

    assert all(0 <= probability <= 1 for probability in saved_probabilities)

    print("Model saved successfully!")
    print(f"Location: {model_path}")
    print("Model reload verification: PASSED")
    print("Prediction verification: PASSED")
    print(f"Verified customers: {len(X_verify):,}")

    return saved_model
