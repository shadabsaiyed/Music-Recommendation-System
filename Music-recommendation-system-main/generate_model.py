import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

print("Loading dataset...")
df = pd.read_csv(os.path.join(BASE_DIR, 'spotify_millsongdata.csv'))

# Remove duplicate songs and sample 5000 for performance
df = df.drop_duplicates(subset='song')
df = df.sample(5000, random_state=42).reset_index(drop=True)

print(f"Using {len(df)} songs...")

# Clean lyrics
df['text'] = df['text'].fillna('').str.lower().str.replace(r'\r\n', ' ', regex=True)

print("Building TF-IDF matrix...")
tfidf = TfidfVectorizer(max_features=3000, stop_words='english')
matrix = tfidf.fit_transform(df['text'])

print("Computing similarity matrix...")
similarity = cosine_similarity(matrix)

print("Saving model files...")
with open(os.path.join(BASE_DIR, 'df.pkl'), 'wb') as f:
    pickle.dump(df, f)
with open(os.path.join(BASE_DIR, 'similarity.pkl'), 'wb') as f:
    pickle.dump(similarity, f)

print("✅ Done! df.pkl and similarity.pkl have been generated.")
print("Now run: streamlit run app.py")
