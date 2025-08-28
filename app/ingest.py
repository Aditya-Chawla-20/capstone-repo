import pandas as pd

def ingest_from_json_files(path_list):
    dfs = [pd.read_json(p) for p in path_list]
    df = pd.concat(dfs, ignore_index=True)
    return df
