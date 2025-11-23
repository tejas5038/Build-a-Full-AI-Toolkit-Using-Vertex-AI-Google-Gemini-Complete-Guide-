# 🚀 Gemini AI Toolkit - Complete Tutorial

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Google Cloud](https://img.shields.io/badge/Google%20Cloud-Vertex%20AI-4285F4.svg)](https://cloud.google.com/vertex-ai)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![YouTube](https://img.shields.io/badge/YouTube-Tutorial-red.svg)](YOUR_YOUTUBE_LINK)

A comprehensive toolkit showcasing three production-ready AI applications built with Google's Gemini API. This repository accompanies the full YouTube tutorial series.

## 🎯 What You'll Build

This repository contains **three complete AI applications**:

1. **📝 Text Analyzer** - Intelligent text analysis with sentiment detection, entity extraction, and summarization
2. **🖼️ Image Analyzer** - Multi-modal image understanding with object detection, OCR, and visual Q&A
3. **💻 Code Reviewer** - AI-powered code review with bug detection, security analysis, and improvement suggestions

## ✨ Features

- ✅ Production-ready code with error handling
- ✅ Modern REST APIs built with Flask
- ✅ Docker support for easy deployment
- ✅ Comprehensive documentation
- ✅ Unit tests included
- ✅ Deploy to Google Cloud Run
- ✅ Cost tracking and optimization
- ✅ Beautiful web interfaces

## 🏗️ Architecture

```
┌─────────────────┐
│   Web Client    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Flask API     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Gemini API     │
│  (Vertex AI)    │
└─────────────────┘
```

## 📋 Prerequisites

- **GCP Account** - [Sign up here](https://cloud.google.com/free) (Free tier available)
- **Python 3.9+** - [Download](https://www.python.org/downloads/)
- **Git** - [Download](https://git-scm.com/downloads)
- **Basic Python knowledge**
- **Understanding of REST APIs**

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/gemini-ai-toolkit.git
cd gemini-ai-toolkit
```

### 2. Set Up Google Cloud

```bash
# Install gcloud CLI
# Visit: https://cloud.google.com/sdk/docs/install

# Login to GCP
gcloud auth login

# Set your project
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable aiplatform.googleapis.com
gcloud services enable run.googleapis.com

# Set application default credentials
gcloud auth application-default login
```

### 3. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings
# Add your GCP project ID
```

### 5. Run the Applications

```bash
# Run Text Analyzer
cd text-analyzer
python app.py
# Visit: http://localhost:5001

# Run Image Analyzer
cd image-analyzer
python app.py
# Visit: http://localhost:5002

# Run Code Reviewer
cd code-reviewer
python app.py
# Visit: http://localhost:5003
```

## 📁 Project Structure

```
gemini-ai-toolkit/
├── README.md                      # This file
├── LICENSE                        # MIT License
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment variables template
├── .gitignore                     # Git ignore rules
│
├── text-analyzer/                 # Text analysis application
│   ├── app.py                     # Flask application
│   ├── gemini_client.py           # Gemini API client
│   ├── templates/                 # HTML templates
│   │   └── index.html
│   └── static/                    # CSS, JS, images
│       └── style.css
│
├── image-analyzer/                # Image analysis application
│   ├── app.py                     # Flask application
│   ├── gemini_client.py           # Gemini API client
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
│
├── code-reviewer/                 # Code review application
│   ├── app.py                     # Flask application
│   ├── gemini_client.py           # Gemini API client
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
│
├── shared/                        # Shared utilities
│   ├── __init__.py
│   ├── config.py                  # Configuration management
│   └── utils.py                   # Helper functions
│
├── deployment/                    # Deployment configurations
│   ├── Dockerfile.text
│   ├── Dockerfile.image
│   ├── Dockerfile.code
│   └── cloudbuild.yaml
│
├── docs/                          # Documentation
│   ├── setup-guide.md
│   ├── api-reference.md
│   └── deployment.md
│
└── tests/                         # Unit tests
    ├── test_text_analyzer.py
    ├── test_image_analyzer.py
    └── test_code_reviewer.py
```

## 🎬 Video Tutorial

Watch the complete tutorial series on YouTube:

📺 **[Full Tutorial Playlist](YOUR_YOUTUBE_PLAYLIST_LINK)**

### Episode Breakdown:
- **Part 1**: Introduction & Setup (10 min)
- **Part 2**: Building Text Analyzer (12 min)
- **Part 3**: Building Image Analyzer (12 min)
- **Part 4**: Building Code Reviewer (12 min)
- **Part 5**: Deployment to Cloud Run (8 min)

## 💻 Application Details

### 1. Text Analyzer

Analyzes text using Gemini's language understanding:

**Features:**
- Sentiment analysis (positive/negative/neutral)
- Named entity recognition (people, places, organizations)
- Key phrase extraction
- Text summarization
- Language detection
- Content categorization

**API Endpoints:**
- `POST /analyze` - Analyze text
- `POST /sentiment` - Get sentiment only
- `POST /summarize` - Summarize text

**Example:**
```python
import requests

response = requests.post('http://localhost:5001/analyze', 
    json={'text': 'Your text here'})
print(response.json())
```

### 2. Image Analyzer

Multi-modal image understanding with Gemini:

**Features:**
- Object detection and labeling
- Scene understanding
- OCR (text extraction)
- Image description generation
- Visual question answering
- Content moderation

**API Endpoints:**
- `POST /analyze` - Analyze image
- `POST /describe` - Generate description
- `POST /ocr` - Extract text
- `POST /question` - Visual Q&A

**Example:**
```python
import requests

with open('image.jpg', 'rb') as f:
    response = requests.post('http://localhost:5002/analyze',
        files={'image': f})
print(response.json())
```

### 3. Code Reviewer

AI-powered code analysis and review:

**Features:**
- Bug detection
- Security vulnerability scanning
- Code quality assessment
- Performance optimization suggestions
- Best practice recommendations
- Documentation generation

**API Endpoints:**
- `POST /review` - Complete code review
- `POST /security` - Security analysis
- `POST /optimize` - Optimization suggestions
- `POST /explain` - Code explanation

**Example:**
```python
import requests

code = """
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
"""

response = requests.post('http://localhost:5003/review',
    json={'code': code, 'language': 'python'})
print(response.json())
```

## 🚢 Deployment

### Deploy to Google Cloud Run

Each application can be deployed independently:

```bash
# Deploy Text Analyzer
cd text-analyzer
gcloud run deploy text-analyzer \
    --source . \
    --region us-central1 \
    --allow-unauthenticated

# Deploy Image Analyzer
cd image-analyzer
gcloud run deploy image-analyzer \
    --source . \
    --region us-central1 \
    --allow-unauthenticated

# Deploy Code Reviewer
cd code-reviewer
gcloud run deploy code-reviewer \
    --source . \
    --region us-central1 \
    --allow-unauthenticated
```

Detailed deployment instructions: [docs/deployment.md](docs/deployment.md)

## 📊 Cost Estimation

Based on Gemini 1.5 Flash pricing:

| Application | Cost per 1K requests* | Monthly (10K req) |
|-------------|----------------------|-------------------|
| Text Analyzer | ~$0.15 | ~$1.50 |
| Image Analyzer | ~$0.30 | ~$3.00 |
| Code Reviewer | ~$0.20 | ~$2.00 |

*Estimates based on average token usage. Actual costs may vary.

**Tips to minimize costs:**
- Use Gemini Flash instead of Pro
- Implement response caching
- Optimize prompt length
- Set reasonable token limits

## 🧪 Testing

Run the test suite:

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

## 🛡️ Security Best Practices

- ✅ Never commit API keys or credentials
- ✅ Use environment variables for configuration
- ✅ Implement rate limiting in production
- ✅ Validate and sanitize all inputs
- ✅ Use HTTPS in production
- ✅ Implement proper error handling
- ✅ Add authentication for production deployments

## 📚 Additional Resources

- [Gemini API Documentation](https://cloud.google.com/vertex-ai/docs/generative-ai/model-reference/gemini)
- [Vertex AI Python SDK](https://cloud.google.com/python/docs/reference/aiplatform/latest)
- [Google Cloud Run Documentation](https://cloud.google.com/run/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Tejas Pravinbhai Patel**

- 💼 Software Development Engineer at Amazon Retail
- 🔬 IEEE Independent Researcher
- 📍 Irving, Texas
- 🔗 LinkedIn: [Your LinkedIn](YOUR_LINKEDIN)
- 🐦 Twitter: [Your Twitter](YOUR_TWITTER)
- 📧 Email: your.email@example.com

## 🙏 Acknowledgments

- Google Cloud for Vertex AI and Gemini API
- The open-source community
- All contributors and supporters

## ⭐ Star History

If you find this project helpful, please consider giving it a star ⭐

---

**Built with ❤️ using Google Gemini API**

**#GoogleCloud #Gemini #AI #MachineLearning #Python #Flask #Tutorial**
