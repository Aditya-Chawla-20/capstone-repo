import joblib
import matplotlib.pyplot as plt
import numpy as np
import os
if not os.path.exists('models/baseline_model.joblib'):
    print('Place a baseline model at models/baseline_model.joblib to run this script.')
    exit(0)
baseline = joblib.load('models/baseline_model.joblib')
X = np.random.randn(200, baseline.n_features_in_)
y_true = np.random.randn(200)
yb = baseline.predict(X)
plt.scatter(y_true, yb, label='baseline')
plt.xlabel('true')
plt.ylabel('pred')
plt.legend()
plt.savefig('comparison.png')
print('Wrote comparison.png')
