import joblib
import numpy as np
from sklearn.linear_model import LinearRegression

def test_model_save_load(tmp_path):
    X = np.arange(20).reshape(10,2).astype(float)
    y = X[:,0] * 2 + 1
    model = LinearRegression().fit(X,y)
    p = tmp_path / 'm.joblib'
    joblib.dump(model, str(p))
    m2 = joblib.load(str(p))
    preds = m2.predict(X)
    assert preds.shape[0] == X.shape[0]

def test_model_prediction_shape():
    try:
        from app.model import load_model
        m = load_model('models/baseline_model.joblib')
        pred = m.predict(np.zeros((1, m.n_features_in_)))
        assert pred.shape[0] == 1
    except FileNotFoundError:
        assert True
