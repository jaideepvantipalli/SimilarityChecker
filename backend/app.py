"""
Flask Backend API for Text Similarity Checker

This module provides a REST API endpoint for calculating text similarity
using TF-IDF and Cosine Similarity.

Author: NLP Engineer
Date: 2026-02-03
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from similarity_engine import calculate_similarity
import logging
import os

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for React frontend
# In production, this will use the ALLOWED_ORIGINS environment variable
# In development, it allows all origins
allowed_origins = os.environ.get('ALLOWED_ORIGINS', '*')
if allowed_origins != '*':
    allowed_origins = [origin.strip() for origin in allowed_origins.split(',')]

CORS(app, resources={r"/api/*": {"origins": allowed_origins}})

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route('/api/similarity', methods=['POST'])
def compute_similarity():
    """
    API endpoint to calculate similarity between two sentences.
    
    Expected JSON payload:
    {
        "sentence1": "First sentence text",
        "sentence2": "Second sentence text"
    }
    
    Returns:
    {
        "success": true,
        "data": {
            "original": {
                "sentence1": "...",
                "sentence2": "..."
            },
            "preprocessed": {
                "sentence1": "...",
                "sentence2": "..."
            },
            "tokens": {
                "sentence1": [...],
                "sentence2": [...]
            },
            "tfidf": {
                "features": [...],
                "vector1": {...},
                "vector2": {...}
            },
            "similarity": {
                "score": 0.75,
                "percentage": 75.0,
                "interpretation": "..."
            }
        }
    }
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate input
        if not data:
            return jsonify({
                'success': False,
                'error': 'No JSON data provided'
            }), 400
        
        sentence1 = data.get('sentence1', '').strip()
        sentence2 = data.get('sentence2', '').strip()
        
        # Validate sentences
        if not sentence1 or not sentence2:
            return jsonify({
                'success': False,
                'error': 'Both sentences must be non-empty'
            }), 400
        
        logger.info(f"Processing similarity request for: '{sentence1[:50]}...' and '{sentence2[:50]}...'")
        
        # Calculate similarity
        result = calculate_similarity(sentence1, sentence2)
        
        # Check if preprocessing resulted in empty sentences
        if result.get('error'):
            return jsonify({
                'success': False,
                'error': result['error']
            }), 400
        
        # Return successful response
        return jsonify({
            'success': True,
            'data': result
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Internal server error: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify API is running.
    """
    return jsonify({
        'success': True,
        'message': 'Text Similarity API is running',
        'version': '1.0.0'
    }), 200


@app.route('/', methods=['GET'])
def home():
    """
    Root endpoint with API information.
    """
    return jsonify({
        'message': 'Text Similarity Checker API',
        'version': '1.0.0',
        'endpoints': {
            '/api/similarity': 'POST - Calculate similarity between two sentences',
            '/api/health': 'GET - Health check'
        }
    }), 200


if __name__ == '__main__':
    logger.info("Starting Flask API server...")
    logger.info("API will be available at http://localhost:5000")
    logger.info("Endpoints:")
    logger.info("  POST /api/similarity - Calculate text similarity")
    logger.info("  GET  /api/health - Health check")
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
