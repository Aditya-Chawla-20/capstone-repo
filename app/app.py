from flask import Flask, request, jsonify
import joblib
import os
from app.model import load_model, predict_for_country
import logging
from logging.handlers import RotatingFileHandler

app = Flask(__name__)

# Logging setup
logfile = os.environ.get("APP_LOG", "logs/app.log")
if not os.path.exists(os.path.dirname(logfile)):
    os.makedirs(os.path.dirname(logfile), exist_ok=True)
handler = RotatingFileHandler(logfile, maxBytes=5_000_000, backupCount=2)
handler.setLevel(logging.INFO)
app.logger.addHandler(handler)

MODEL_PATH = os.environ.get("MODEL_PATH", "models/baseline_model.joblib")
try:
    model = load_model(MODEL_PATH)
except Exception as e:
    app.logger.warning('Model not loaded: %s', e)
    model = None

@app.route('/predict')
def predict():
    country = request.args.get('country')
    try:
        if model is None:
            return jsonify({'error': 'model not available'}), 500
        if country and country.lower() != 'all':
            pred = predict_for_country(model, country)
            return jsonify({'country': country, 'prediction': float(pred)})
        else:
            pred = predict_for_country(model, None)  # aggregated
            return jsonify({'country': 'all', 'prediction': float(pred)})
    except Exception as e:
        app.logger.exception('Prediction failed')
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
