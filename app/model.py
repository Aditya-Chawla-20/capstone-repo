import joblib
import numpy as np
import os

def load_model(path):
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    return joblib.load(path)

def predict_for_country(model, country=None):
    # The model expects a row-level feature vector. For simple demonstration
    # we aggregate or select by country. Replace with actual feature extraction.
    if country is None:
        X = np.zeros((1, model.n_features_in_))
    else:
        idx = sum([ord(c) for c in country]) % model.n_features_in_
        X = np.zeros((1, model.n_features_in_))
        X[0, idx] = 1.0
    return model.predict(X)[0]
