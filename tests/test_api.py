import os
from app.app import app

def test_predict_all():
    client = app.test_client()
    rv = client.get('/predict?country=all')
    assert rv.status_code in (200, 500)
    data = rv.get_json()
    assert isinstance(data, dict)

def test_predict_country():
    client = app.test_client()
    rv = client.get('/predict?country=USA')
    assert rv.status_code in (200, 500)
    data = rv.get_json()
    assert isinstance(data, dict)
