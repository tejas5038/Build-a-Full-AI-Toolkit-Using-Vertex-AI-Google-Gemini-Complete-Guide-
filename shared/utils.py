"""Shared utilities for Gemini AI Toolkit.

This file exists to make `from shared import ...` work reliably.
It includes:
  - Gemini init + generate helpers
  - Flask decorators
  - Input validation
  - Cost estimation (simple placeholder)
  - Logger
"""

import os
import time
import logging
from functools import wraps
from flask import jsonify
from google import genai

# -----------------
# logging
# -----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("shared")

# -----------------
# Gemini helpers
# -----------------
def init_gemini():
    """Initialize Gemini client using google-genai SDK in Vertex AI mode."""
    project_id = os.getenv("GCP_PROJECT_ID") or os.getenv("GOOGLE_CLOUD_PROJECT")
    location = os.getenv("GCP_LOCATION", "us-central1")
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    if not project_id:
        raise ValueError("GCP_PROJECT_ID not set in environment")

    client = genai.Client(
        vertexai=True,
        project=project_id,
        location=location,
    )
    return client, model_name


def generate_text(prompt: str) -> str:
    """Simple helper for text generation."""
    client, model_name = init_gemini()
    resp = client.models.generate_content(
        model=model_name,
        contents=prompt,
    )
    return resp.text

# -----------------
# Flask decorators
# -----------------
def handle_errors(f):
    """Decorator to handle errors consistently across all routes."""
    @wraps(f)
    def decorated(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except ValueError as e:
            logger.error(f"Validation error: {e}")
            return jsonify({"error": "Validation error", "message": str(e)}), 400
        except Exception as e:
            logger.exception("Unexpected error")
            return jsonify({"error": "Internal server error", "message": str(e)}), 500
    return decorated


def track_request_time(f):
    """Decorator to log request duration."""
    @wraps(f)
    def decorated(*args, **kwargs):
        start = time.time()
        result = f(*args, **kwargs)
        ms = (time.time() - start) * 1000
        logger.info(f"{f.__name__} took {ms:.2f} ms")
        return result
    return decorated

# -----------------
# Validation / cost
# -----------------
def validate_text_input(text: str) -> str:
    if text is None:
        raise ValueError("text is required")
    text = str(text).strip()
    if not text:
        raise ValueError("text cannot be empty")
    if len(text) > 20000:
        raise ValueError("text too long (max 20k chars)")
    return text


def estimate_cost(input_tokens, output_tokens, model_name="gemini-2.5-flash"):
    """Very simple placeholder cost estimator.

    If you want real pricing, plug rates in here.
    For now returns token counts and zero cost.
    """
    input_tokens = int(input_tokens or 0)
    output_tokens = int(output_tokens or 0)
    return {
        "model": model_name,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "input_rate_per_million_usd": 0,
        "output_rate_per_million_usd": 0,
        "input_cost_usd": 0,
        "output_cost_usd": 0,
        "total_cost_usd": 0
    }
