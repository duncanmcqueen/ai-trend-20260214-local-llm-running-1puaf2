#!/usr/bin/env python3
"""
LocalMind
Run LLMs locally with a clean web interface
"""

from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def index():
    """Main page"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/process', methods=['POST'])
def process():
    """API endpoint for processing"""
    data = request.json
    # TODO: Implement core functionality
    return jsonify({"status": "success", "message": "Processed"})

# Simple HTML template for UI
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>LocalMind</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }
        h1 { color: #333; }
        .container { background: #f5f5f5; padding: 20px; border-radius: 8px; }
        button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #0056b3; }
    </style>
</head>
<body>
    <h1>LocalMind</h1>
    <div class="container">
        <p>Run LLMs locally with a clean web interface</p>
        <p><strong>Features:</strong></p>
        <ul>
            <li>Model management</li>
            <li>Chat interface</li>
            <li>API endpoints</li>
        </ul>
        <button onclick="alert('Feature coming soon!')">Try It</button>
    </div>
</body>
</html>
"""

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
