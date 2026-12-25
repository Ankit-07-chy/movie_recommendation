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

app = ASGIMiddleware(fastapi_app)
