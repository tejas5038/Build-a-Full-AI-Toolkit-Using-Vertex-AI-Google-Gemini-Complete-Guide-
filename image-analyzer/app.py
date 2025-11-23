"""
Image Analyzer Flask Application
Powered by Google Gemini API
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, render_template, jsonify
from gemini_client import GeminiImageAnalyzer
from shared import handle_errors, track_request_time, validate_image_file, estimate_cost, logger
import json

app = Flask(__name__)

try:
    gemini_client = GeminiImageAnalyzer()
    logger.info("Image Analyzer initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Gemini client: {str(e)}")
    gemini_client = None

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
@handle_errors
@track_request_time
def analyze_image():
    """Analyze image comprehensively"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    validate_image_file(file)
    
    image_bytes = file.read()
    mime_type = file.content_type or 'image/jpeg'
    
    result = gemini_client.analyze_image(image_bytes, mime_type)
    
    try:
        analysis_data = json.loads(result['analysis'])
    except json.JSONDecodeError:
        analysis_data = {'raw_response': result['analysis']}
    
    cost = estimate_cost(
        result['usage']['input_tokens'],
        result['usage']['output_tokens']
    )
    
    return jsonify({
        'success': True,
        'analysis': analysis_data,
        'usage': result['usage'],
        'cost': cost
    })

@app.route('/api/describe', methods=['POST'])
@handle_errors
@track_request_time
def describe_image():
    """Get image description"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    validate_image_file(file)
    
    image_bytes = file.read()
    mime_type = file.content_type or 'image/jpeg'
    
    result = gemini_client.describe_image(image_bytes, mime_type)
    
    return jsonify({
        'success': True,
        'description': result['description'],
        'usage': result['usage']
    })

@app.route('/api/ocr', methods=['POST'])
@handle_errors
@track_request_time
def extract_text():
    """Extract text from image"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    validate_image_file(file)
    
    image_bytes = file.read()
    mime_type = file.content_type or 'image/jpeg'
    
    result = gemini_client.extract_text_ocr(image_bytes, mime_type)
    
    try:
        ocr_data = json.loads(result['result'])
    except json.JSONDecodeError:
        ocr_data = {'text': result['result']}
    
    return jsonify({
        'success': True,
        'ocr': ocr_data,
        'usage': result['usage']
    })

@app.route('/api/question', methods=['POST'])
@handle_errors
@track_request_time
def visual_qa():
    """Visual question answering"""
    if not gemini_client:
        return jsonify({'error': 'Service not available'}), 503
    
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    validate_image_file(file)
    
    question = request.form.get('question', '')
    if not question:
        return jsonify({'error': 'Question required'}), 400
    
    image_bytes = file.read()
    mime_type = file.content_type or 'image/jpeg'
    
    result = gemini_client.visual_question_answering(image_bytes, question, mime_type)
    
    return jsonify({
        'success': True,
        'answer': result['answer'],
        'question': result['question'],
        'usage': result['usage']
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy' if gemini_client else 'degraded',
        'service': 'image-analyzer'
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5002))
    app.run(host='0.0.0.0', port=port, debug=True)
