from pandas import DataFrame
from matplotlib.pyplot import figure, title, xlabel, ylabel, tight_layout, savefig, close
from seaborn import barplot

def plot_feature_importance(xgb_model, top_n = 10):
    preprocessor = xgb_model.named_steps['preprocessor']
    classifier = xgb_model.named_steps['classifier']

    feature_names = preprocessor.get_feature_names_out()
    clean_names = [name.replace('num__', '').replace('cat__', '') for name in feature_names]
    importances = classifier.feature_importances_

    importance_df = (DataFrame({'feature': clean_names, 'importance': importances}).sort_values(by = 'importance', ascending = False).head(top_n))

    fig = figure(figsize = (10, 8))
    barplot(data = importance_df, x = 'importance', y = 'feature', color = '#2b5c8f')
    title(f'Top {top_n} Churn Predictors (XGBoost Feature Importance)', fontsize = 14, fontweight = 'bold')
    xlabel('Importance Score', fontsize = 12)
    ylabel('Feature', fontsize = 12)
    tight_layout()

    savefig('result/top_10_predictors.png')
    close(fig)

    print(f"\nTop {top_n} Churn Predictors:")
    print(importance_df.to_string(index = False))

    return importance_df