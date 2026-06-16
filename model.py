import pandas as pd
import numpy as np

def predict_30_days(model, last_data):
    future_dates = pd.date_range(
        start=last_data.index[-1],
        periods=31,
        freq="D"
    )[1:]

    preds = model.predict(30)  # oder eigener logic

    return pd.DataFrame({
        "date": future_dates,
        "forecast": preds
    })