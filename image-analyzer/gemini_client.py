"""
Gemini client for image analysis
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import vertexai
from vertexai.generative_models import GenerativeModel, GenerationConfig, Part
from shared import Config, logger

class GeminiImageAnalyzer:
    """Client for image analysis using Gemini"""
    
    def __init__(self):
        """Initialize the Gemini client"""
        Config.validate()
        
        vertexai.init(
            project=Config.GCP_PROJECT_ID,
            location=Config.GCP_REGION
        )
        
        self.model = GenerativeModel(Config.GEMINI_MODEL)
        
        self.generation_config = GenerationConfig(
            temperature=Config.DEFAULT_TEMPERATURE,
            top_p=Config.DEFAULT_TOP_P,
            top_k=Config.DEFAULT_TOP_K,
            max_output_tokens=Config.DEFAULT_MAX_OUTPUT_TOKENS,
        )
        
        logger.info(f"Initialized Gemini Image Analyzer with model: {Config.GEMINI_MODEL}")
    
    def analyze_image(self, image_bytes, mime_type="image/jpeg"):
        """Comprehensive image analysis"""
        
        image_part = Part.from_data(image_bytes, mime_type=mime_type)
        
        prompt = """Analyze this image and provide JSON:

{
  "description": "detailed description",
  "objects": ["detected objects"],
  "scene": "scene type",
  "colors": ["dominant colors"],
  "text_detected": "any text or empty",
  "mood": "overall mood",
  "people": "people description or none"
}

Return ONLY JSON."""

        response = self.model.generate_content(
            [image_part, prompt],
            generation_config=self.generation_config
        )
        
        response_text = response.text.strip()
        
        if response_text.startswith('```json'):
            response_text = response_text[7:]
        if response_text.startswith('```'):
            response_text = response_text[3:]
        if response_text.endswith('```'):
            response_text = response_text[:-3]
        
        return {
            'analysis': response_text.strip(),
            'usage': {
                'input_tokens': response.usage_metadata.prompt_token_count,
                'output_tokens': response.usage_metadata.candidates_token_count,
                'total_tokens': response.usage_metadata.total_token_count
            }
        }
    
    def describe_image(self, image_bytes, mime_type="image/jpeg"):
        """Generate natural language description"""
        
        image_part = Part.from_data(image_bytes, mime_type=mime_type)
        
        prompt = """Describe this image in detail (2-3 paragraphs):
- What you see
- The setting  
- Notable details
- Overall composition"""

        response = self.model.generate_content(
            [image_part, prompt],
            generation_config=self.generation_config
        )
        
        return {
            'description': response.text.strip(),
            'usage': {'total_tokens': response.usage_metadata.total_token_count}
        }
    
    def extract_text_ocr(self, image_bytes, mime_type="image/jpeg"):
        """Extract text from image"""
        
        image_part = Part.from_data(image_bytes, mime_type=mime_type)
        
        prompt = """Extract all text from this image. Return JSON:
{"text": "extracted text", "language": "language", "confidence": "high/medium/low"}
Return ONLY JSON."""

        response = self.model.generate_content(
            [image_part, prompt],
            generation_config=self.generation_config
        )
        
        response_text = response.text.strip()
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0].strip()
        
        return {
            'result': response_text,
            'usage': {'total_tokens': response.usage_metadata.total_token_count}
        }
    
    def visual_question_answering(self, image_bytes, question, mime_type="image/jpeg"):
        """Answer questions about the image"""
        
        image_part = Part.from_data(image_bytes, mime_type=mime_type)
        
        prompt = f"""Answer this question about the image:

Question: {question}

Provide a clear answer based on what you see."""

        response = self.model.generate_content(
            [image_part, prompt],
            generation_config=self.generation_config
        )
        
        return {
            'answer': response.text.strip(),
            'question': question,
            'usage': {'total_tokens': response.usage_metadata.total_token_count}
        }
