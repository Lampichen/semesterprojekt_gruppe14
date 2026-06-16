import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Forecast Dashboard", layout="wide")

st.title("📊 30-Tage Forecast Dashboard (UI Mock)")

# -------------------------
# Fake Daten erzeugen
# -------------------------

np.random.seed(42)

# Historie (letzte 90 Tage)
dates_hist = pd.date_range(end=pd.Timestamp.today(), periods=90)
values_hist = np.cumsum(np.random.randn(90)) + 100

history = pd.DataFrame({
    "date": dates_hist,
    "value": values_hist
})

# Forecast (30 Tage)
dates_forecast = pd.date_range(start=dates_hist[-1], periods=31)[1:]
forecast_values = values_hist[-1] + np.cumsum(np.random.randn(30))

forecast = pd.DataFrame({
    "date": dates_forecast,
    "forecast": forecast_values
})

# -------------------------
# UI Controls (nur Deko)
# -------------------------

horizon = st.slider("Forecast Horizon (UI only)", 7, 60, 30)

forecast = forecast.iloc[:horizon]

# -------------------------
# Plot
# -------------------------

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(history["date"], history["value"], label="History")
ax.plot(forecast["date"], forecast["forecast"], label="Forecast")

ax.set_title("History + Forecast (Mock Data)")
ax.legend()

st.pyplot(fig)

# -------------------------
# Tabelle
# -------------------------

st.subheader("📅 Forecast Table")

st.dataframe(forecast)

# -------------------------
# Optional: KPI Cards
# -------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Last Value", f"{history['value'].iloc[-1]:.2f}")
col2.metric("Forecast End", f"{forecast['forecast'].iloc[-1]:.2f}")
col3.metric("Change", f"{forecast['forecast'].iloc[-1] - history['value'].iloc[-1]:.2f}")