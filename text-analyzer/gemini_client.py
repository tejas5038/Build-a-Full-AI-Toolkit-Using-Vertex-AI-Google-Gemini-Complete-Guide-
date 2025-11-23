"""
Gemini client for text analysis (google-genai SDK)
"""
import logging
from typing import Any, Dict, Optional

from google.genai import types
from shared.utils import init_gemini

logger = logging.getLogger(__name__)


class GeminiTextAnalyzer:
    """Client for text analysis using Gemini (google-genai)."""

    def __init__(
        self,
        temperature: float = 0.2,
        top_p: float = 0.9,
        top_k: int = 40,
        max_output_tokens: int = 2048,
    ):
        self.client, self.model_name = init_gemini()

        self.generation_config = {
            "temperature": temperature,
            "top_p": top_p,
            "top_k": top_k,
            "max_output_tokens": max_output_tokens,
        }

        logger.info(f"Initialized GeminiTextAnalyzer with model: {self.model_name}")

    # -------------------------------------
    # Internal Helpers
    # -------------------------------------
    def _clean_jsonish_text(self, text: str) -> str:
        t = text.strip()
        if t.startswith("```json"):
            t = t[len("```json"):].strip()
        elif t.startswith("```"):
            t = t[len("```"):].strip()
        if t.endswith("```"):
            t = t[:-3].strip()
        return t

    def _extract_usage(self, response: Any) -> Dict[str, Optional[int]]:
        usage = getattr(response, "usage_metadata", None)
        return {
            "input_tokens": getattr(usage, "prompt_token_count", None),
            "output_tokens": getattr(usage, "candidates_token_count", None),
            "total_tokens": getattr(usage, "total_token_count", None),
        }

    def _generate(self, prompt: str):
        """Correct google-genai call (NO generation_config arg)."""
        cfg = types.GenerateContentConfig(**self.generation_config)

        return self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config=cfg,
        )

    # -------------------------------------
    # Public analysis APIs
    # -------------------------------------
    def analyze_text(self, text: str) -> Dict[str, Any]:
        prompt = f"""Analyze the following text and provide a comprehensive analysis in JSON format:

Text: "{text}"

Provide the analysis as a JSON object with these fields:
- sentiment: object with "label" and "score"
- entities: array of objects with "text", "type", "salience"
- key_phrases: array of strings
- summary: 2-3 sentence summary
- language: detected language
- categories: list of categories
- word_count: integer
- readability: easy/medium/hard

Return ONLY valid JSON.
"""
        response = self._generate(prompt)
        cleaned = self._clean_jsonish_text(response.text)
        return {"analysis": cleaned, "usage": self._extract_usage(response)}

    def get_sentiment(self, text: str) -> Dict[str, Any]:
        prompt = f"""Analyze the sentiment of this text:

"{text}"

Return ONLY this JSON:
{{
  "sentiment": "positive"|"negative"|"neutral",
  "confidence": 0-1,
  "explanation": "brief explanation"
}}
"""
        response = self._generate(prompt)
        cleaned = self._clean_jsonish_text(response.text)
        return {"result": cleaned, "usage": self._extract_usage(response)}

    def summarize_text(self, text: str, max_sentences: int = 3) -> Dict[str, Any]:
        prompt = f"""Summarize the following text in {max_sentences} sentences or fewer:

"{text}"
"""
        response = self._generate(prompt)
        return {
            "summary": response.text.strip(),
            "usage": self._extract_usage(response)
        }

    def extract_entities(self, text: str) -> Dict[str, Any]:
        prompt = f"""Extract all named entities from this text:

"{text}"

Return ONLY a JSON array like:
[
  {{
    "text": "",
    "type": "PERSON|ORG|LOCATION|DATE|PRODUCT|EVENT|OTHER",
    "context": ""
  }}
]
"""
        response = self._generate(prompt)
        cleaned = self._clean_jsonish_text(response.text)
        return {"entities": cleaned, "usage": self._extract_usage(response)}
