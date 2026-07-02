from flask import Flask, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder='.')

# Route to serve your main index.html dashboard
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

# A sample API route for your model data if your frontend needs to fetch it
@app.route('/api/predict', methods=['GET'])
def predict():
    # This is where your future machine learning logic can return data
    return jsonify({"status": "success", "message": "Aurum AI Engine Live"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
