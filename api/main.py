from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

# Keeping my custom imports
from model.recommendation import Recommendation
from api.validator import Movie

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title="Movie Recommender API")

# 1. Setup for HTML templates
templates = Jinja2Templates(directory=BASE_DIR / "frontend")  # looks for index.html here

# Single recommender instance reused across requests (artifacts are cached)
recommender = Recommendation()


@app.get("/", tags=["Home"], response_class=HTMLResponse)
async def home(request: Request):
    """
    Renders the main landing page of the website.
    """
    return templates.TemplateResponse(request, "index.html")


@app.post("/recommend", tags=["Recommendation"])
async def recommend(movie: Movie):
    """
    Receives movie title as JSON and returns a list of recommendations.
    """
    try:
        result = recommender.recommendation(movie.title)

        # Extract the results list from the recommendation response
        recommendations = result.get("results", [])
        return {"success": True, "result": recommendations}
    except HTTPException as e:
        # Re-raise HTTPException (includes 404 for movie not found)
        raise e
    except Exception as e:
        # Catch any other exception
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing recommendation: {str(e)}",
        )


@app.get("/health", tags=["Health"])
def health():
    return JSONResponse(
        status_code=200,
        content={"status": "ok"},
    )
