import pandas as pd

def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    # Parse timestamps
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["stime"] = pd.to_datetime(df["stime"])
    df["dtime"] = pd.to_datetime(df["dtime"])

    return df
