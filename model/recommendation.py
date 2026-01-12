import pickle
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path
from fastapi import HTTPException, status

# base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# load artifacts
data = pickle.load(open(BASE_DIR / "model" / "data.pkl", "rb"))
tfidf = pickle.load(open(BASE_DIR / "model" / "tfidf.pkl", "rb"))
X_text = pickle.load(open(BASE_DIR / "model" / "X_text.pkl", "rb"))


class Recommendation:
    def recommendation(self, title: str, n: int = 10):
        # Case-insensitive search
        matching_titles = data[data['title'].str.lower() == title.lower()]
        
        if matching_titles.empty:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{title} not found in database"
            )

        idx = matching_titles.index[0]

        sim_scores = cosine_similarity(
            X_text[idx].reshape(1, -1),
            X_text
        ).flatten()

        similar_indices = sim_scores.argsort()[-(n + 1):-1][::-1]

        return {
            "success": True,
            "input_title": title,
            "results": data['title'].iloc[similar_indices].tolist()
        }

