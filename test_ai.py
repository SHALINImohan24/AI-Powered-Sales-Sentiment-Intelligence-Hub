from pysentimiento import create_analyzer # type: ignore
import pandas as pd # type: ignore

print("1. Loading your cleaned data...")
df = pd.read_csv('data/cleaned_reviews.csv')

print("2. Starting AI Model (Downloading if first time)...")
# This loads the Portuguese sentiment brain
analyzer = create_analyzer(task="sentiment", lang="pt")

print("3. Testing AI on 10 reviews...")
sample = df.head(10).copy()
sample['sentiment'] = sample['review_comment_message'].apply(lambda x: analyzer.predict(x).output)

print("\n--- RESULTS ---")
print(sample[['review_comment_message', 'sentiment']])
