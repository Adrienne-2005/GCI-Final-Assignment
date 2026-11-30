def models(df):
    from .model.cleanup import cleanup
    from .model.split import split_data
    from .model.preprocess import build_preprocessor
    from .model.train import train_models
    from .model.evaluate import evaluate_model
    from .model.explain import plot_feature_importance
    from .model.watchlist import generate_watchlist

    X, y, customer_ids = cleanup(df)
    X_train, X_test, y_train, y_test = split_data(X, y)

    preprocessor = build_preprocessor(X_train)
    baseline_model, xgb_model = train_models(preprocessor, X_train, y_train)

    evaluate_model(baseline_model, X_test, y_test, model_name = "Logistic Regression", threshold = 0.45)
    y_prob_xgb, y_pred_xgb = evaluate_model(xgb_model, X_test, y_test, model_name = "XGBoost", threshold = 0.45)
    importance_df = plot_feature_importance(xgb_model, top_n = 10)
    watchlist = generate_watchlist(X_test, customer_ids, y_prob_xgb, top_n = 20)

    return xgb_model, X_test.head(1000)