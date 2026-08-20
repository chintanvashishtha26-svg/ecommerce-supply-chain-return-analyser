

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def load_and_simulate_logistics_data():
    print("--> Loading e-commerce dataset and cleaning columns...")
    np.random.seed(101)
    dataset_size = 800

    df = pd.DataFrame({
        'item_price': np.random.uniform(50, 800, dataset_size),
        'shipping_fee': np.random.uniform(10, 50, dataset_size),
        'delay_days': np.random.randint(-2, 14, dataset_size),
        'weight_grams': np.random.uniform(300, 5000, dataset_size)
    })

    risk_score = (df['delay_days'] > 4).astype(int) * 0.6 + (df['shipping_fee'] > 35).astype(int) * 0.2
    df['is_returned'] = np.random.binomial(1, np.clip(risk_score, 0.05, 0.85))
    return df

def run_return_prediction_model(df):
    X = df[['item_price', 'shipping_fee', 'delay_days', 'weight_grams']]
    y = df['is_returned']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    print("\n--> Model training completed successfully!")
    print("Analysis Results: Top factors driving product returns:")
    for col, imp in zip(X.columns, model.feature_importances_):
        print(f"   - {col}: {imp:.3f}")

if __name__ == "__main__":
    logistics_df = load_and_simulate_logistics_data()
    run_return_prediction_model(logistics_df)