from sklearn.ensemble import RandomForestRegressor

def train_model(df):

    X = df[[

        'order_dow',
        'order_hour_of_day',
        'days_since_prior_order'

    ]]

    y = df['order_number']

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    return model