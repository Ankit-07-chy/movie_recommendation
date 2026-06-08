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
  - `data_scrape.py` - Placeholder script for dataset scraping or preparation.
- `requirements.txt` - Python dependencies.
- `Dockerfile` - Docker configuration to containerize the app.

## Features

- Web UI for interactive movie recommendation searches.
- FastAPI backend with a `/recommend` POST endpoint.
- Movie title validation with Pydantic.
- Cosine similarity-based recommendations from precomputed text features.
- Health check endpoint at `/health`.

## Requirements

- Python 3.12+
- `requirements.txt` dependencies installed.
- The model module expects the following precomputed artifacts in the `model/` directory:
  - `data.pkl`
  - `tfidf.pkl`
  - `X_text.pkl`

> Note: These pickle artifacts are required for `model/recommendation.py` to function and are not included in this repository snapshot.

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

- If the app fails to start with missing pickle files, confirm that `model/data.pkl`, `model/tfidf.pkl`, and `model/X_text.pkl` exist and are accessible.
- If the UI cannot connect, verify `uvicorn` is running and you are using the correct host/port.

## License

No license specified.
