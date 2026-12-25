# Movie Recommendation System

A simple movie recommendation web app built with FastAPI and a lightweight scikit-learn similarity model. Users can enter a movie title in the browser and receive similar movie suggestions based on text similarity.

## Project Structure

- `api/`
  - `main.py` - FastAPI application with site routing and recommendation endpoint.
  - `validator.py` - Pydantic model for request validation.
- `frontend/`
  - `index.html` - Single-page UI for entering movie titles and showing recommendations.
- `model/`
  - `recommendation.py` - Recommendation logic using precomputed TF-IDF vectors and cosine similarity.
  - `model_create.ipynb` - Notebook for creating or experimenting with the model preprocessing and training pipeline.
- `dataset/`
  - `movies.csv` - Bundled movie catalog (title, genres, tagline, keywords, overview).
  - `data_scrape.py` - Placeholder script for extending the dataset.
- `model/build_model.py` - Rebuilds the pickled model artifacts from `dataset/movies.csv`.
- `api/index.py` - Serverless entry point for Vercel (adapts FastAPI/ASGI to WSGI).
- `requirements.txt` - Python dependencies.
- `Dockerfile` - Docker configuration to containerize the app.
- `vercel.json` - Routes all requests to the serverless function on Vercel.

## Features

- Web UI for interactive movie recommendation searches.
- FastAPI backend with a `/recommend` POST endpoint.
- Movie title validation with Pydantic.
- Cosine similarity-based recommendations from precomputed text features.
- Health check endpoint at `/health`.

## Requirements

- Python 3.12+
- `requirements.txt` dependencies installed.
- The model module loads these precomputed artifacts from the `model/` directory:
  - `data.pkl`
  - `tfidf.pkl`
  - `X_text.pkl`

> They ship with the repository. To rebuild them after editing `dataset/movies.csv`, run:
>
> ```powershell
> python model/build_model.py
> ```

## Install and Run Locally

1. Create a virtual environment and activate it:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Start the application:

```powershell
uvicorn api.main:app --reload --host 127.0.0.1 --port 8000
```

4. Open the app in your browser:

```text
http://127.0.0.1:8000
```

## API Endpoints

### `GET /`

Serves the frontend UI from `frontend/index.html`.

### `POST /recommend`

Request body:

```json
{
  "title": "Inception"
}
```

Response:

```json
{
  "success": true,
  "result": ["Movie A", "Movie B", "Movie C", ...]
}
```

If the title is not found, the endpoint returns a `404` with a message like:

```json
{
  "detail": "<title> not found in database"
}
```

### `GET /health`

Returns a simple service health check:

```json
{
  "status": "ok"
}
```

## Deploy to Vercel

The repository is wired for Vercel's Python runtime. `vercel.json` routes every request to the serverless function in `api/index.py`, which adapts the FastAPI app (ASGI) to WSGI with `a2wsgi`.

1. Push the repository to GitHub and import it into Vercel (or use the existing project link).
2. Vercel installs `requirements.txt` automatically and deploys the app.
3. The app is served at your project's `.vercel.app` URL. Every push to `main` updates production; pushes to other branches create preview URLs.

## Docker

Build the Docker image:

```powershell
docker build -t movie-recommender .
```

Run the container:

```powershell
docker run -p 8000:8000 movie-recommender
```

Then visit:

```text
http://localhost:8000
```

## Notes

- The frontend UI performs a POST request to `/recommend` and displays returned movie recommendations.
- The backend uses scikit-learn's `cosine_similarity` on TF-IDF vectors loaded from the `model/` folder.
- If you want to build or update the model, use `model/model_create.ipynb` and save the generated artifacts to `model/`.

## Troubleshooting

- If the app fails to start with missing pickle files, confirm that `model/data.pkl`, `model/tfidf.pkl`, and `model/X_text.pkl` exist, or regenerate them with `python model/build_model.py`.
- If the UI cannot connect, verify `uvicorn` is running and you are using the correct host/port.


