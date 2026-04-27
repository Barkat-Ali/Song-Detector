import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle


df = pd.read_csv("model/lyrics_dataset.csv")
X = df['lyrics']

# Train TF-IDF vectorizer
tfidf = TfidfVectorizer(stop_words='english', max_features=5000)
tfidf.fit(X)


with open("model/tfidf.pkl", "wb") as f:
    pickle.dump(tfidf, f)

print("TF-IDF vectorizer trained and saved!")
