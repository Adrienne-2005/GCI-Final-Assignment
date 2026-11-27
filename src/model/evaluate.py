from matplotlib.pyplot import figure, title, savefig, close
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, roc_auc_score, classification_report


def evaluate_model(model, X_test, y_test, model_name = "XGBoost", threshold = 0.45):
    y_prob = model.predict_proba(X_test)[:, 1]
    y_pred_default = (y_prob >= 0.50).astype(int)
    y_pred_tuned = (y_prob >= threshold).astype(int)

    auc_score = roc_auc_score(y_test, y_prob)
    print(f"\ {model_name} Evaluation")
    print(f"ROC-AUC Score: {auc_score:.4f}")

    print("\nClassification Report (Default Threshold = 0.50):")
    print(classification_report(y_test, y_pred_default))

    print(f"Classification Report (Tuned Threshold = {threshold}):")
    print(classification_report(y_test, y_pred_tuned))

    cm = confusion_matrix(y_test, y_pred_tuned)
    fig = figure(figsize = (10, 8))
    ax = fig.add_subplot(111)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Retained (0)", "Churned (1)"])
    disp.plot(cmap = "Blues", ax = ax, values_format = "d")
    title(f"{model_name} Confusion Matrix (Threshold = {threshold})", fontsize = 15, fontweight = "bold")
    
    savefig(f"result/{model_name.lower().replace(' ', '_')}_confusion_matrix.png")
    close(fig)

    return y_prob, y_pred_tuned