from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Watermark Remover API is running!"

@app.route('/remove', methods=['POST'])
def remove_watermark():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    # Simulate processing (no actual AI logic in this demo)
    return jsonify({'message': 'Watermark removed (simulated)'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
