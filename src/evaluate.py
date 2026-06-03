from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

def evaluate_model(model, X, y):

    predictions = model.predict(X)

    rmse = np.sqrt(
        mean_squared_error(y, predictions)
    )

    r2 = r2_score(y, predictions)

    return rmse, r2