import pandas as pd

# 1. Load everything
master_data = pd.read_csv('data/cleaned_reviews.csv') # Original sales + text
sentiment_data = pd.read_csv('data/sentiment_results.csv') # AI Sentiment
forecast_data = pd.read_csv('data/sales_forecast_results.csv') # AI Forecast

# 2. Add Sentiment back to Master
# Namma 1000 sample-ku panna sentiment-a master table-oda merge pandrom
final_dashboard_df = pd.merge(master_data, sentiment_data[['review_id', 'sentiment']], on='review_id', how='left')

# 3. Handle Forecast (Forecast is a separate table, so we save it as it is)
# We will use two tables in our Dashboard: 
# Table A: Sales + Sentiment (Historical)
# Table B: Sales Forecast (Future)

# 4. Save final files
final_dashboard_df.to_csv('data/DASHBOARD_MAIN.csv', index=False)
forecast_data.to_csv('data/DASHBOARD_FORECAST.csv', index=False)

print("Final files ready for Power BI / Tableau!")
print("- DASHBOARD_MAIN.csv (Sales + Sentiment)")
print("- DASHBOARD_FORECAST.csv (AI Predictions)")
