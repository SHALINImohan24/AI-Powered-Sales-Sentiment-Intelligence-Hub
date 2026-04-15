import pandas as pd # type: ignore

# 1. Loading the 5 core files from your 'data' folder
# Unga folder name 'data' nu check pannikonga
orders = pd.read_csv('data/olist_orders_dataset.csv')
items = pd.read_csv('data/olist_order_items_dataset.csv')
reviews = pd.read_csv('data/olist_order_reviews_dataset.csv')
products = pd.read_csv('data/olist_products_dataset.csv')
translation = pd.read_csv('data/product_category_name_translation.csv')

# 2. Sequential Merging (Onna join pandrom)
# Orders + Items
df = pd.merge(orders, items, on='order_id')

# + Products
df = pd.merge(df, products, on='product_id')

# + Category Translations (Portuguese to English)
df = pd.merge(df, translation, on='product_category_name')

# + Reviews (Sentiment Analysis-ku idhu thaan base)
df_master = pd.merge(df, reviews, on='order_id')

# 3. Clean-up: Date columns-a correct-ana format-ku mathurom
df_master['order_purchase_timestamp'] = pd.to_datetime(df_master['order_purchase_timestamp'])

# 4. Result check
print("Master Table ready! Rows and Columns:", df_master.shape)
print(df_master[['order_purchase_timestamp', 'product_category_name_english', 'review_comment_message']].head())

# 1. Empty reviews-a remove pandrom (Text illama AI analyze panna mudiyathu)
df_ready = df_master.dropna(subset=['review_comment_message']).copy()

# 2. Basic Text Cleaning (Small letters mathurom)
df_ready['review_comment_message'] = df_ready['review_comment_message'].str.lower()

# 3. Quick Check: Ippo evlo reviews iruku-nu papom
print("Reviews with text count:", len(df_ready))

# 4. Save this 'Clean Data' as a new CSV (Processing speed-ku helpful-ah irukum)
df_ready.to_csv('data/cleaned_reviews.csv', index=False)

print("Cleaned reviews saved successfully!")

from pysentimiento import create_analyzer # type: ignore
import pandas as pd # type: ignore

# 1. Load the cleaned data
df_ready = pd.read_csv('data/cleaned_reviews.csv')

# 2. Setup the AI Analyzer (Portuguese language-ku)
analyzer = create_analyzer(task="sentiment", lang="pt")

# 3. Test with a small sample first (Top 1000 reviews)
# Ellathaiyum panna time aagum, so trial-ku 1000 mattum edukurom
df_sample = df_ready.head(1000).copy()

print("AI is analyzing sentiment... please wait...")

# AI prediction function
def get_sentiment(text):
    return analyzer.predict(text).output

# Apply AI to our text
df_sample['sentiment'] = df_sample['review_comment_message'].apply(get_sentiment)

# 4. Result-a check pannunga
print(df_sample[['review_comment_message', 'sentiment']].head(10))

# 5. Save the AI results
df_sample.to_csv('data/sentiment_results.csv', index=False)
print("AI Sentiment Analysis for sample completed and saved!")

# --- Corrected Daily Sales Aggregation ---

# 1. Set the date as index first (Resampling-ku idhu thaan proper way)
df_master = df_master.set_index('order_purchase_timestamp')

# 2. Daily sales-ah resample pandrom (Summing price for each day)
sales_forecast_data = df_master['price'].resample('D').sum().reset_index()

# 3. Column names-ah mathurom
sales_forecast_data.columns = ['date', 'sales']

# 4. Check results
print("\n--- Daily Sales Data (Fixed) ---")
print(sales_forecast_data.head())

# 5. Save for Dashboard
sales_forecast_data.to_csv('data/daily_sales_data.csv', index=False)
print("Daily sales data saved successfully!")
