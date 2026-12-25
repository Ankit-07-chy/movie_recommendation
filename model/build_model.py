"""Rebuild the recommender's pickled artifacts from dataset/movies.csv.

Produces in model/:
- data.pkl    pandas DataFrame with the movie catalog (title, genres, ...)
- tfidf.pkl   fitted TfidfVectorizer
- X_text.pkl  sparse TF-IDF matrix used for cosine similarity

Run from the project root:  python model/build_model.py
"""
import pickle
import re
import string
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

MODEL_DIR = Path(__file__).resolve().parent
DATASET_PATH = MODEL_DIR.parent / "dataset" / "movies.csv"


def clean(text: str) -> str:
    """Lowercase, strip punctuation and collapse whitespace."""
    text = str(text).lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    return " ".join(text.split())


def build() -> None:
    data = pd.read_csv(DATASET_PATH).fillna("")
    data = data.drop_duplicates(subset=["title"]).reset_index(drop=True)

    data["combined_text"] = (
        data["overview"] + " " + data["tagline"] + " " + data["keywords"] + " " + data["genres"]
    ).apply(clean)

    tfidf = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=1,
        max_df=0.9,
    )
    X_text = tfidf.fit_transform(data["combined_text"])

    with open(MODEL_DIR / "data.pkl", "wb") as f:
        pickle.dump(data, f)
    with open(MODEL_DIR / "tfidf.pkl", "wb") as f:
        pickle.dump(tfidf, f)
    with open(MODEL_DIR / "X_text.pkl", "wb") as f:
        pickle.dump(X_text, f)

    print(f"Built artifacts for {len(data)} movies in {MODEL_DIR}")


if __name__ == "__main__":
    build()
