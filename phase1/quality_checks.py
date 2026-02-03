import pandas as pd

def run_quality_checks(agg: pd.DataFrame) -> None:
    assert (agg["request_count"] > 0).all(), "Zero request_count found"

    assert (agg["latency_p99"] >= agg["latency_p90"]).all(), \
        "Latency percentiles invalid"

    rate_sum = (
        agg["success_rate"]
        + agg["error_4xx_rate"]
        + agg["error_5xx_rate"]
    )

    assert (rate_sum <= 1.01).all(), "Error + success rates exceed 1"

    print("Phase 1 quality checks passed ✅")
