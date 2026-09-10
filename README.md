# Gemini AI Toolkit on Google Cloud

A practical collection of **three end-to-end AI applications** built with **Google Gemini on Vertex AI**, Flask, Docker, and Cloud Run deployment patterns.

The goal of this repository is to show how the same Gemini foundation can support different developer use cases: text intelligence, multimodal image understanding, and AI-assisted code review.

## Google technology focus

- **Gemini on Vertex AI** for generative and multimodal AI
- **Google Cloud Run** for serverless deployment
- **Google Cloud authentication** for local and deployed environments
- **Cloud-native application design** using containerized services

## Included applications

| Application | What it demonstrates |
|---|---|
| **Text Analyzer** | Sentiment, summarization, entity/key-phrase extraction, language detection, and categorization |
| **Image Analyzer** | Multimodal image understanding, OCR-style extraction, scene interpretation, and visual Q&A |
| **Code Reviewer** | AI-assisted bug detection, security review, explanation, and optimization suggestions |

## Architecture

```text
Web Client
   ↓
Flask REST API
   ↓
Gemini on Vertex AI
   ↓
Structured application response
   ↓
Cloud Run deployment
```

Each application is intentionally separated so developers can study, run, and deploy one use case at a time.

## Repository structure

```text
gemini-ai-toolkit/
├── text-analyzer/
│   ├── app.py
│   ├── gemini_client.py
│   ├── templates/
│   └── static/
├── image-analyzer/
│   ├── app.py
│   ├── gemini_client.py
│   ├── templates/
│   └── static/
├── code-reviewer/
│   ├── app.py
│   ├── gemini_client.py
│   ├── templates/
│   └── static/
├── shared/
├── deployment/
├── docs/
├── tests/
├── requirements.txt
└── README.md
```

## Quick start

### 1. Clone

```bash
git clone https://github.com/tejas5038/Build-a-Full-AI-Toolkit-Using-Vertex-AI-Google-Gemini-Complete-Guide-.git
cd Build-a-Full-AI-Toolkit-Using-Vertex-AI-Google-Gemini-Complete-Guide-
```

### 2. Create a Python environment

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On Windows:

```powershell
venv\Scripts\activate
```

### 3. Configure Google Cloud

Authenticate and select your project:

```bash
gcloud auth login
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID
```

Enable the services required by the applications:

```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable run.googleapis.com
```

Create your local environment configuration from the provided example file and supply your project-specific values.

### 4. Run an application

Text Analyzer:

```bash
cd text-analyzer
python app.py
```

Image Analyzer:

```bash
cd image-analyzer
python app.py
```

Code Reviewer:

```bash
cd code-reviewer
python app.py
```

## Application details

### Text Analyzer

Demonstrates Gemini-based language analysis through focused REST endpoints for tasks such as sentiment analysis, summarization, and structured text understanding.

Example request:

```python
import requests

response = requests.post(
    "http://localhost:5001/analyze",
    json={"text": "Google Cloud makes it easy to deploy AI services."},
)
print(response.json())
```

### Image Analyzer

Demonstrates multimodal Gemini workflows for image description, visual questions, scene understanding, and text extraction from images.

Example request:

```python
import requests

with open("image.jpg", "rb") as image:
    response = requests.post(
        "http://localhost:5002/analyze",
        files={"image": image},
    )
print(response.json())
```

### Code Reviewer

Demonstrates how Gemini can be integrated into a developer workflow for code explanation, bug analysis, security-oriented review, and optimization suggestions.

Example request:

```python
import requests

code = """
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
"""

response = requests.post(
    "http://localhost:5003/review",
    json={"code": code, "language": "python"},
)
print(response.json())
```

## Deploy to Cloud Run

Each service can be deployed independently. For example:

```bash
cd text-analyzer
gcloud run deploy text-analyzer \
  --source . \
  --region us-central1 \
  --allow-unauthenticated
```

Repeat the same pattern for the other applications after configuring the environment they require.

For production use, review authentication, authorization, secrets management, observability, quotas, model configuration, and rate limiting before exposing any endpoint publicly.

## Testing

Run the repository test suite with:

```bash
pytest tests/ -v
```

For coverage reporting:

```bash
pytest tests/ --cov=. --cov-report=html
```

## Security and engineering considerations

The repository is structured around practices that matter when moving AI demos toward real applications:

- keep credentials and API secrets outside source control
- validate and sanitize external input
- add authentication for non-public workloads
- use HTTPS and managed cloud identity in deployment
- enforce reasonable token and request limits
- add rate limiting and observability before production use
- test model-dependent workflows as application behavior evolves

## Developer education use

The toolkit is suitable for:

- Gemini and Vertex AI workshops
- Google Cloud demos
- hands-on developer sessions
- multimodal AI tutorials
- AI application architecture discussions
- Cloud Run deployment walkthroughs

## Selected upstream open-source contributions

I also contribute to open-source projects in the Google ecosystem:

- [Google Magika — PR #1443](https://github.com/google/magika/pull/1443) — merged upstream
- [Google Highway — PR #3361](https://github.com/google/highway/pull/3361) — merged upstream

## Author

**Tejas Pravinbhai Patel**  
Software Development Engineer | AI, distributed systems, and cloud engineering  
GitHub: [@tejas5038](https://github.com/tejas5038)

## Contributing

Issues and pull requests that improve the examples, documentation, tests, or developer experience are welcome.

## License

MIT
