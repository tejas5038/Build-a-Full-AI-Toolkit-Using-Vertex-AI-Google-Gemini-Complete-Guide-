"""
Code Reviewer Flask Application
Powered by Google Gemini API
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, render_template, jsonify
from gemini_client import GeminiCodeReviewer
from shared import handle_errors, track_request_time, validate_text_input, estimate_cost, logger
import json

app = Flask(__name__)

try:
    gemini_client = GeminiCodeReviewer()
    logger.info("Code Reviewer initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Gemini client: {str(e)}")
    gemini_client = None

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/api/review', methods=['POST'])
@handle_errors
@track_request_time
def review_code():
    """Comprehensive code review"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    data = request.get_json()
    code = validate_text_input(data.get('code', ''), max_length=50000)
    language = data.get('language', 'python')
    
    result = gemini_client.review_code(code, language)
    
    try:
        review_data = json.loads(result['review'])
    except json.JSONDecodeError:
        review_data = {'raw_response': result['review']}
    
    cost = estimate_cost(
        result['usage']['input_tokens'],
        result['usage']['output_tokens']
    )
    
    return jsonify({
        'success': True,
        'review': review_data,
        'usage': result['usage'],
        'cost': cost
    })

@app.route('/api/security', methods=['POST'])
@handle_errors
@track_request_time
def security_audit():
    """Security-focused audit"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    data = request.get_json()
    code = validate_text_input(data.get('code', ''), max_length=50000)
    language = data.get('language', 'python')
    
    result = gemini_client.security_audit(code, language)
    
    try:
        security_data = json.loads(result['security_issues'])
    except json.JSONDecodeError:
        security_data = []
    
    return jsonify({
        'success': True,
        'security_issues': security_data,
        'usage': result['usage']
    })

@app.route('/api/improve', methods=['POST'])
@handle_errors
@track_request_time
def suggest_improvements():
    """Suggest improvements"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    data = request.get_json()
    code = validate_text_input(data.get('code', ''), max_length=50000)
    language = data.get('language', 'python')
    
    result = gemini_client.suggest_improvements(code, language)
    
    return jsonify({
        'success': True,
        'improvements': result['improvements'],
        'usage': result['usage']
    })

@app.route('/api/explain', methods=['POST'])
@handle_errors
@track_request_time
def explain_code():
    """Explain code"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    data = request.get_json()
    code = validate_text_input(data.get('code', ''), max_length=50000)
    language = data.get('language', 'python')
    
    result = gemini_client.explain_code(code, language)
    
    return jsonify({
        'success': True,
        'explanation': result['explanation'],
        'usage': result['usage']
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy' if gemini_client else 'degraded',
        'service': 'code-reviewer'
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5003))
    app.run(host='0.0.0.0', port=port, debug=True)
