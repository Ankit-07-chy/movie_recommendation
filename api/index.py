"""Vercel serverless entry point.

Vercel's Python runtime expects a WSGI application, while the app itself is
ASGI (FastAPI). a2wsgi adapts one to the other, and vercel.json routes every
request to this single function.

Because Vercel hands the function the *rewritten* path (/api/index) and no
original-path header, vercel.json carries the original path through the
rewrite as the ``_path`` query parameter and it is restored here before the
FastAPI app sees the request.
"""
import os
import sys
from urllib.parse import parse_qsl, unquote, urlencode

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from a2wsgi import ASGIMiddleware  # noqa: E402

from api.main import app as fastapi_app  # noqa: E402

_wsgi_app = ASGIMiddleware(fastapi_app)


def app(environ, start_response):
    params = parse_qsl(environ.get("QUERY_STRING", ""), keep_blank_values=True)
    original_path = next((v for k, v in params if k == "_path"), "/")

    environ["PATH_INFO"] = unquote(original_path) or "/"
    environ["QUERY_STRING"] = urlencode([(k, v) for k, v in params if k != "_path"])

    return _wsgi_app(environ, start_response)
