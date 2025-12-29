"""
Flask Backend for Welfare Scheme Chatbot
Serves the HTML interface and provides API endpoints
"""

from flask import Flask, render_template, jsonify, request, send_from_directory
from flask_cors import CORS
import json
import os
from chatbot import WelfareSchemeBot

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize chatbot
bot = WelfareSchemeBot()

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, JSON)"""
    return send_from_directory('.', filename)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Process chat messages and return bot response"""
    try:
        data = request.get_json()
        user_input = data.get('message', '')
        
        if not user_input:
            return jsonify({'error': 'No message provided'}), 400
        
        # Process with chatbot
        result = bot.process_input(user_input)
        
        # Format response
        response = {
            'success': True,
            'user_profile': result['user_profile'],
            'eligible_schemes': result['eligible_schemes'],
            'schemes_count': result['schemes_count'],
            'response': result['response']
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/schemes', methods=['GET'])
def get_schemes():
    """Get all available schemes"""
    try:
        with open('schemes_database.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Welfare Scheme Chatbot API is running',
        'schemes_loaded': len(bot.eligibility_matcher.schemes)
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)