import pandas as pd
from phase1.config import TIMEOUT_MS, MAX_LATENCY_MS

def add_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    # Minute bucket
    df["minute_ts"] = df["timestamp"].dt.floor("min")

    # Latency in ms
    df["latency_ms"] = (df["dtime"] - df["stime"]).dt.total_seconds() * 1000

    # Drop invalid latency
    df = df[(df["latency_ms"] >= 0) & (df["latency_ms"] <= MAX_LATENCY_MS)]

    # Response code flags
    df["is_success"] = df["response_code"].between(200, 299)
    df["is_4xx"] = df["response_code"].between(400, 499)
    df["is_5xx"] = df["response_code"].between(500, 599)

    df["is_timeout"] = (
        (df["response_code"] == 504) |
        (df["latency_ms"] > TIMEOUT_MS)
    )

    return df
