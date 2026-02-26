
import pandas as pd
from prophet import Prophet

df = pd.read_csv("ev_global_data.csv")

# Filter one country (important)
df = df[df["country"] == "India"]

df = df.groupby("year")["ev_sales"].sum().reset_index()
df.columns = ["ds", "y"]
df["ds"] = pd.to_datetime(df["ds"], format="%Y")

model = Prophet()
model.fit(df)

future = model.make_future_dataframe(periods=5, freq="Y")
forecast = model.predict(future)

forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].to_csv(
    "forecast_output.csv", index=False
)