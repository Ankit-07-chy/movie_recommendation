"""Vercel serverless entry point.

Vercel's Python runtime expects a WSGI application, while the app itself is
ASGI (FastAPI). a2wsgi adapts one to the other, and vercel.json routes every
request to this single function.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from a2wsgi import ASGIMiddleware  # noqa: E402

from api.main import app as fastapi_app  # noqa: E402

_wsgi_app = ASGIMiddleware(fastapi_app)


def app(environ, start_response):
    # Temporary debug: inspect what Vercel passes to the function.
    headers = {k: v for k, v in environ.items() if k.startswith("HTTP_X_")}
    print(
        "[v0] PATH_INFO:", environ.get("PATH_INFO"),
        "| REQUEST_URI:", environ.get("REQUEST_URI"),
        "| SCRIPT_NAME:", environ.get("SCRIPT_NAME"),
        "| X headers:", headers,
        flush=True,
    )
    return _wsgi_app(environ, start_response)
