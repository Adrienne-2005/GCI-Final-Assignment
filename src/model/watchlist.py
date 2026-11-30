from numpy import round, select
from pandas import DataFrame

def generate_watchlist(X_test, customer_ids, y_prob, top_n=20):
    watchlist = DataFrame({
        'Customer_ID': customer_ids.loc[X_test.index].values,
        'Churn_Probability': round(y_prob * 100, 2)
    }, index=X_test.index)

    watchlist['Risk_Tier'] = select(
        [
            watchlist['Churn_Probability'] > 70,
            watchlist['Churn_Probability'] >= 50
        ],
        [
            'High Risk (>70%)',
            'Medium Risk (50%-70%)'
        ],
        default='Low Risk (<50%)'
    )

    conditions = [
        X_test['eqpdays'] > 365,
        X_test['usage_trend_ratio'] < 0.80,
        X_test['overage_share'] > 0.15,
        X_test['drop_rate'] > 0.05
    ]

    triggers = [
        'Aging Equipment (>365 days)',
        'Usage Drop (>20% vs 6-mo avg)',
        'Bill Shock (High Overage Share)',
        'Network Frustration (High Drop Rate)'
    ]

    offers = [
        'Proactive Handset Upgrade Discount',
        '3-Month Bonus Minutes / Loyalty Credit',
        'Right-Size Plan Tier Upgrade',
        'Network Priority Check + Service Credit'
    ]

    watchlist['Primary_Trigger'] = select(conditions, triggers, default='General Lifecycle Attrition')
    watchlist['Recommended_Offer'] = select(conditions, offers, default='Personalized Check-In & Loyalty Perk')

    watchlist = watchlist.sort_values(by = 'Churn_Probability', ascending=False).reset_index(drop = True)
    watchlist.to_csv('result/data/customer_risk_watchlist.csv', index=False)

    print(f"\nRisk Tier Breakdown (Test Set):")
    print(watchlist['Risk_Tier'].value_counts())
    print(f"\nTop {top_n} High-Risk Customers Watchlist:")
    print(watchlist.head(top_n).to_string(index = False))

    return watchlist