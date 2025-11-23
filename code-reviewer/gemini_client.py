"""
Gemini client for code review and analysis
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import vertexai
from vertexai.generative_models import GenerativeModel, GenerationConfig
from shared import Config, logger

class GeminiCodeReviewer:
    """Client for code review using Gemini"""
    
    def __init__(self):
        """Initialize the Gemini client"""
        Config.validate()
        
        vertexai.init(
            project=Config.GCP_PROJECT_ID,
            location=Config.GCP_REGION
        )
        
        self.model = GenerativeModel(Config.GEMINI_MODEL)
        
        # Lower temperature for more consistent code analysis
        self.generation_config = GenerationConfig(
            temperature=0.2,
            top_p=0.95,
            top_k=40,
            max_output_tokens=3000,
        )
        
        logger.info(f"Initialized Gemini Code Reviewer with model: {Config.GEMINI_MODEL}")
    
    def review_code(self, code, language):
        """Comprehensive code review"""
        
        prompt = f"""Review this {language} code comprehensively. Return JSON:

```{language}
{code}
```

Provide analysis as JSON:
{{
  "overall_quality": "score 1-10",
  "summary": "brief overall assessment",
  "bugs": [
    {{"severity": "high/medium/low", "line": "line number or range", "issue": "description", "fix": "suggested fix"}}
  ],
  "security_issues": [
    {{"severity": "high/medium/low", "issue": "description", "recommendation": "fix"}}
  ],
  "performance_issues": [
    {{"issue": "description", "improvement": "suggestion"}}
  ],
  "best_practices": [
    {{"issue": "description", "recommendation": "better approach"}}
  ],
  "code_smells": ["list of code smells detected"],
  "positive_aspects": ["things done well"]
}}

Return ONLY JSON."""

        response = self.model.generate_content(
            prompt,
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
            'review': response_text.strip(),
            'usage': {
                'input_tokens': response.usage_metadata.prompt_token_count,
                'output_tokens': response.usage_metadata.candidates_token_count,
                'total_tokens': response.usage_metadata.total_token_count
            }
        }
    
    def security_audit(self, code, language):
        """Security-focused code analysis"""
        
        prompt = f"""Perform a security audit on this {language} code:

```{language}
{code}
```

Return JSON array of security issues:
[
  {{
    "severity": "critical/high/medium/low",
    "category": "SQL Injection/XSS/CSRF/etc",
    "description": "detailed description",
    "location": "where in code",
    "remediation": "how to fix",
    "example_fix": "code example"
  }}
]

If no issues found, return empty array. Return ONLY JSON."""

        response = self.model.generate_content(
            prompt,
            generation_config=self.generation_config
        )
        
        response_text = response.text.strip()
        
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0].strip()
        elif '```' in response_text:
            response_text = response_text.split('```')[1].split('```')[0].strip()
        
        return {
            'security_issues': response_text,
            'usage': {'total_tokens': response.usage_metadata.total_token_count}
        }
    
    def suggest_improvements(self, code, language):
        """Suggest code improvements and optimizations"""
        
        prompt = f"""Suggest improvements for this {language} code:

```{language}
{code}
```

Provide:
1. Performance optimizations
2. Code readability improvements
3. Better design patterns
4. Modern language features that could be used

Return as structured text with clear sections."""

        response = self.model.generate_content(
            prompt,
            generation_config=self.generation_config
        )
        
        return {
            'improvements': response.text.strip(),
            'usage': {'total_tokens': response.usage_metadata.total_token_count}
        }
    
    def explain_code(self, code, language):
        """Explain what the code does"""
        
        prompt = f"""Explain this {language} code clearly:

```{language}
{code}
```

Provide:
1. High-level purpose
2. Step-by-step breakdown
3. Key algorithms or patterns used
4. Input/output behavior
5. Potential edge cases

Use clear, beginner-friendly language."""

        response = self.model.generate_content(
            prompt,
            generation_config=self.generation_config
        )
        
        return {
            'explanation': response.text.strip(),
            'usage': {'total_tokens': response.usage_metadata.total_token_count}
        }
