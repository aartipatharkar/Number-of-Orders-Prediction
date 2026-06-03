def preprocess_data(df):

    df = df.dropna()

    df['order_dow'] = df['order_dow'].astype(int)

    df['order_hour_of_day'] = df['order_hour_of_day'].astype(int)

    df['days_since_prior_order'] = (
        df['days_since_prior_order']
        .fillna(0)
    )

    return df