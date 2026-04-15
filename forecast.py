from prophet import Prophet
import pandas as pd
import logging

# Disable unnecessary logging
logging.getLogger('prophet').setLevel(logging.ERROR)
logging.getLogger('cmdstanpy').setLevel(logging.ERROR)

print("1. Loading daily sales data...")
df_sales = pd.read_csv('data/daily_sales_data.csv')

# 2. Rename columns for Prophet
df_prophet = df_sales.rename(columns={'date': 'ds', 'sales': 'y'})

# 3. Initialize and Train the AI Model
print("2. AI is learning your sales patterns...")
model = Prophet(yearly_seasonality=True, daily_seasonality=False, weekly_seasonality=True)
model.fit(df_prophet)

# 4. Create timeline for next 30 days
future = model.make_future_dataframe(periods=30)

# 5. Predict
print("3. Predicting the next 30 days...")
forecast = model.predict(future)

# 6. Save results (FIXED LINE BELOW)
final_forecast = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']]
final_forecast.to_csv('data/sales_forecast_results.csv', index=False)

print("\n--- FORECAST COMPLETED ---")
print(final_forecast.tail())

