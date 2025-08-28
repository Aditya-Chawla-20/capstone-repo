import json
from pathlib import Path
import numpy as np
import pandas as pd

def compute_rmse(y_true, y_pred):
    return float(((y_true - y_pred)**2).mean()**0.5)

if __name__ == '__main__':
    DATA_PATH = Path('monitoring/sample_preds.csv')
    OUT_PATH = Path('monitoring/perf.json')
    if not DATA_PATH.exists():
        print('No sample predictions found; create monitoring/sample_preds.csv')
        exit(0)
    df = pd.read_csv(DATA_PATH)
    rmse = compute_rmse(df['y_true'].values, df['y_pred'].values)
    OUT_PATH.write_text(json.dumps({'rmse': rmse, 'count': len(df)}))
    print('Wrote', OUT_PATH)
