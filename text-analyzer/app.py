import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template

# -------------------------------------------------
# Robust path setup so `shared/` is always found
# -------------------------------------------------
THIS_DIR = Path(__file__).resolve().parent               # .../gemini-ai-toolkit/text-analyzer
ROOT_DIR = THIS_DIR.parent                               # .../gemini-ai-toolkit

for p in (str(ROOT_DIR), str(THIS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

# -------------------------------------------------
# Load env (text-analyzer/.env first, then root)
# -------------------------------------------------
ENV_LOCAL = THIS_DIR / ".env"
ENV_ROOT  = ROOT_DIR / ".env"
if ENV_LOCAL.exists():
    load_dotenv(dotenv_path=ENV_LOCAL)
if ENV_ROOT.exists():
    load_dotenv(dotenv_path=ENV_ROOT)

if not os.getenv("GCP_PROJECT_ID"):
    os.environ["GCP_PROJECT_ID"] = (
        os.getenv("GOOGLE_CLOUD_PROJECT")
        or os.getenv("GCP_PROJECT")
        or ""
    )

print("Loaded ENV from:", ENV_LOCAL)
print("GCP_PROJECT_ID in app:", os.getenv("GCP_PROJECT_ID"))

# -------------------------------------------------
# Import shared (normal import, then fallback)
# -------------------------------------------------
try:
    from shared import (
        handle_errors,
        track_request_time,
        validate_text_input,
        estimate_cost,
        logger,
    )
except ModuleNotFoundError:
    # Fallback: load shared explicitly from file
    import importlib.util
    shared_init = ROOT_DIR / "shared" / "__init__.py"
    spec = importlib.util.spec_from_file_location("shared", shared_init)
    shared = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(shared)  # type: ignore

    handle_errors = shared.handle_errors
    track_request_time = shared.track_request_time
    validate_text_input = shared.validate_text_input
    estimate_cost = shared.estimate_cost
    logger = shared.logger

# -------------------------------------------------
# Import Gemini client (try local, then relative)
# -------------------------------------------------
try:
    from gemini_client import GeminiTextAnalyzer
except ModuleNotFoundError:
    try:
        from .gemini_client import GeminiTextAnalyzer  # type: ignore
    except Exception:
        from text_analyzer.gemini_client import GeminiTextAnalyzer  # last resort

logging.basicConfig(level=logging.INFO)

app = Flask(__name__, static_folder='static', static_url_path='/static')
gemini_client = GeminiTextAnalyzer()

@app.get("/")
def home():
    try:
        return render_template("index.html")
    except Exception:
        return "Text Analyzer running.", 200

# -----------------------------
# ANALYZE
# -----------------------------
@app.route("/analyze", methods=["POST"])
@app.route("/api/analyze", methods=["POST"])
@handle_errors
@track_request_time
def analyze_text():
    data = request.get_json(force=True) or {}
    text = validate_text_input(data.get("text"))
    result = gemini_client.analyze_text(text)

    usage = result.get("usage", {}) or {}
    result["cost"] = estimate_cost(
        usage.get("input_tokens"),
        usage.get("output_tokens"),
        model_name=os.getenv("GEMINI_MODEL"),
    )
    return jsonify(result)

# -----------------------------
# SENTIMENT
# -----------------------------
@app.route("/sentiment", methods=["POST"])
@app.route("/api/sentiment", methods=["POST"])
@handle_errors
@track_request_time
def sentiment():
    data = request.get_json(force=True) or {}
    text = validate_text_input(data.get("text"))
    result = gemini_client.get_sentiment(text)
    if "result" not in result:
        result = {"result": result}
    return jsonify(result)

# -----------------------------
# SUMMARY
# -----------------------------
@app.route("/summary", methods=["POST"])
@app.route("/api/summary", methods=["POST"])
@handle_errors
@track_request_time
def summary():
    data = request.get_json(force=True) or {}
    text = validate_text_input(data.get("text"))
    max_sentences = int(data.get("max_sentences", 3))
    result = gemini_client.summarize_text(text, max_sentences=max_sentences)
    return jsonify(result)

# -----------------------------
# ENTITIES
# -----------------------------
@app.route("/entities", methods=["POST"])
@app.route("/api/entities", methods=["POST"])
@handle_errors
@track_request_time
def entities():
    data = request.get_json(force=True) or {}
    text = validate_text_input(data.get("text"))
    result = gemini_client.extract_entities(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
