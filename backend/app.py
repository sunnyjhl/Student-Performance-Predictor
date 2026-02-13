"""
Student Performance Predictor - Flask Backend API
This Flask application provides an API endpoint to predict student performance
based on various input features using a trained machine learning model.
"""

from flask import Flask, request, jsonify
import pickle
import os

app = Flask(__name__)

# Load the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')


def load_model():
    """Load the trained model from pickle file"""
    try:
        with open(MODEL_PATH, 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        print(f"Error: Model file not found at {MODEL_PATH}")
        print("Please run train_model.py first to create the model.")
        return None
    except Exception as e:
        print(f"Error loading model: {e}")
        return None


# Load model at startup
model = load_model()


@app.route('/')
def index():
    """Home page"""
    return jsonify({
        'message': 'Student Performance Predictor API',
        'version': '1.0.0',
        'endpoints': {
            '/': 'This page',
            '/predict': 'POST - Make a prediction',
            '/health': 'GET - Health check'
        }
    })


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    if model is None:
        return jsonify({
            'status': 'error',
            'message': 'Model not loaded'
        }), 500

    return jsonify({
        'status': 'healthy',
        'model': 'loaded'
    })


@app.route('/predict', methods=['POST'])
def predict():
    """
    Prediction endpoint
    Expected JSON input:
    {
        "study_hours": float,
        "previous_score": float,
        "attendance": float,
        "sleep_hours": float,
        "extracurricular": float,
        "homework_hours": float
    }

    Returns:
    {
        "predicted_score": float,
        "status": "success"
    }
    """
    # Check if model is loaded
    if model is None:
        return jsonify({
            'error': 'Model not loaded. Please run train_model.py first.'
        }), 500

    # Get JSON data from request
    try:
        data = request.get_json()
    except Exception as e:
        return jsonify({
            'error': 'Invalid JSON data'
        }), 400

    # Validate input data
    required_fields = ['study_hours', 'previous_score', 'attendance',
                       'sleep_hours', 'extracurricular', 'homework_hours']

    for field in required_fields:
        if field not in data:
            return jsonify({
                'error': f'Missing required field: {field}'
            }), 400

        # Validate numeric values
        try:
            value = float(data[field])
        except (ValueError, TypeError):
            return jsonify({
                'error': f'Invalid value for {field}: must be a number'
            }), 400

        # Validate range
        if field in ['study_hours', 'sleep_hours']:
            if value < 0 or value > 24:
                return jsonify({
                    'error': f'{field} must be between 0 and 24'
                }), 400
        elif field in ['previous_score', 'attendance']:
            if value < 0 or value > 100:
                return jsonify({
                    'error': f'{field} must be between 0 and 100'
                }), 400
        elif field == 'extracurricular':
            if value < 0 or value > 40:
                return jsonify({
                    'error': f'{field} must be between 0 and 40'
                }), 400
        elif field == 'homework_hours':
            if value < 0 or value > 50:
                return jsonify({
                    'error': f'{field} must be between 0 and 50'
                }), 400

    # Prepare features for prediction
    features = [[
        data['study_hours'],
        data['previous_score'],
        data['attendance'],
        data['sleep_hours'],
        data['extracurricular'],
        data['homework_hours']
    ]]

    # Make prediction
    try:
        prediction = model.predict(features)[0]

        # Ensure prediction is within valid range
        prediction = max(0, min(100, prediction))

        return jsonify({
            'predicted_score': round(prediction, 2),
            'status': 'success',
            'input': {
                'study_hours': data['study_hours'],
                'previous_score': data['previous_score'],
                'attendance': data['attendance'],
                'sleep_hours': data['sleep_hours'],
                'extracurricular': data['extracurricular'],
                'homework_hours': data['homework_hours']
            }
        })

    except Exception as e:
        return jsonify({
            'error': f'Prediction failed: {str(e)}'
        }), 500


if __name__ == '__main__':
    print("=" * 50)
    print("Student Performance Predictor API v1.0")
    print("=" * 50)

    if model is not None:
        print("✓ Model loaded successfully")
        print("✓ API is ready to accept predictions")
    else:
        print("✗ Warning: Model not loaded!")
        print("  Please run: python train_model.py")

    print("\nAPI will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 50)

    app.run(debug=True, host='0.0.0.0', port=5000)
