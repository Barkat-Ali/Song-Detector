from flask import Flask, render_template, request
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)


with open("model/tfidf.pkl", "rb") as f:
    tfidf = pickle.load(f)

df = pd.read_csv("model/lyrics_dataset.csv")

# Precompute lyric vectors for efficiency
lyrics_vectors = tfidf.transform(df['lyrics'])

@app.route("/", methods=["GET", "POST"])
def index():
    top_matches = []
    prediction = None

    if request.method == "POST":
        lyrics = request.form.get("lyrics", "").strip()

        if lyrics:
            try:
                
                exact_title_match = df[df['title'].str.lower() == lyrics.lower()]
                if not exact_title_match.empty:
                    row = exact_title_match.iloc[0]
                    prediction = row['title']
                    top_matches.append({
                        'title': row['title'],
                        'url': row['url'],
                        'similarity': 100.0  
                    })
                else:
                    
                    input_vector = tfidf.transform([lyrics])
                    similarity_scores = cosine_similarity(input_vector, lyrics_vectors)[0]
                    df['similarity'] = similarity_scores

                    
                    THRESHOLD = 0.07
                    matches = df[df['similarity'] >= THRESHOLD].sort_values(
                        by='similarity', ascending=False
                    )

                    if matches.empty:
                        prediction = "❌ No matching song found"
                        top_matches = []
                    elif len(matches) == 1:
                        row = matches.iloc[0]
                        prediction = row['title']
                        top_matches.append({
                            'title': row['title'],
                            'url': row['url'],
                            'similarity': round(row['similarity'] * 100, 1)
                        })
                    else:
                        
                        for _, row in matches.head(3).iterrows():
                            top_matches.append({
                                'title': row['title'],
                                'url': row['url'],
                                'similarity': round(row['similarity'] * 100, 1)
                            })
                        prediction = top_matches[0]['title']

            except Exception as e:
                print("Error:", e)
                prediction = "❌ No matching song found"
                top_matches = []

    return render_template("index.html", top_matches=top_matches, prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)
