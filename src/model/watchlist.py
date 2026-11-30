from numpy import round, select
from pandas import DataFrame
from pathlib import Path
from numpy import isfinite

def generate_watchlist(X_test, customer_ids, y_prob, top_n=20):
    assert len(X_test) == len(y_prob)
    assert X_test.index.is_unique
    assert customer_ids.is_unique

    assert isfinite(y_prob).all()
    assert ((y_prob >= 0) & (y_prob <= 1)).all()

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
    watchlist = watchlist.sort_values(by=['Churn_Probability', 'Customer_ID'], ascending=[False, True]).reset_index(drop=True)

    assert len(watchlist) == len(X_test)
    assert watchlist['Customer_ID'].is_unique
    assert watchlist['Churn_Probability'].between(0, 100).all()

    project_root = Path(__file__).resolve().parents[2]
    csv_path = project_root / 'result/data/customer_risk_watchlist.csv'

    csv_path.parent.mkdir(parents=True, exist_ok=True)
    watchlist.to_csv(csv_path, index=False)

    print(f"\nRisk Tier Breakdown (Test Set):")
    print(watchlist['Risk_Tier'].value_counts())
    print(f"\nTop {top_n} High-Risk Customers Watchlist:")
    print(watchlist.head(top_n).to_string(index = False))

    return watchlist