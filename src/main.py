import logging
from flask import Flask, request, jsonify

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

@app.route('/')
def home():
    """Return a friendly HTTP greeting."""
    app.logger.info("Home endpoint accessed")
    return jsonify(message="Welcome to the Flask API! 🚀")

@app.route('/hello/<name>')
def greet(name):
    """Personalized greeting endpoint"""
    app.logger.info(f"Greeting requested for {name}")
    return jsonify(message=f"Hello, {name}! 👋")

@app.route('/sum', methods=['POST'])
def sum_numbers():
    """Sum numbers from JSON input: {'a': 5, 'b': 10}"""
    try:
        data = request.get_json()
        a = data.get('a')
        b = data.get('b')
        if a is None or b is None:
            return jsonify(error="Please provide both 'a' and 'b'"), 400
        result = a + b
        app.logger.info(f"Sum calculated: {a} + {b} = {result}")
        return jsonify(result=result)
    except Exception as e:
        app.logger.error(f"Error in /sum: {e}")
        return jsonify(error="Invalid input format"), 400

@app.errorhandler(500)
def server_error(e):
    app.logger.exception('An internal error occurred during a request.')
    return jsonify(error=str(e)), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
