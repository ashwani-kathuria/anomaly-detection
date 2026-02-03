import numpy as np
import pandas as pd
from phase1.config import GROUP_KEYS

def aggregate_minute_metrics(df: pd.DataFrame) -> pd.DataFrame:
    agg = (
        df.groupby(GROUP_KEYS)
          .agg(
              request_count=("api_id", "count"),

              success_rate=("is_success", "mean"),
              error_4xx_rate=("is_4xx", "mean"),
              error_5xx_rate=("is_5xx", "mean"),
              timeout_rate=("is_timeout", "mean"),

              latency_p90=("latency_ms", lambda x: np.percentile(x, 90)),
              latency_p99=("latency_ms", lambda x: np.percentile(x, 99)),

              avg_request_size=("request_size", "mean"),
              avg_response_size=("response_size", "mean"),
          )
          .reset_index()
    )

    # Attach service_id as metadata
    api_service_map = (
        df[["api_id", "service_id"]]
        .drop_duplicates()
        .set_index("api_id")
    )

    agg["service_id"] = agg["api_id"].map(api_service_map["service_id"])

    return agg
