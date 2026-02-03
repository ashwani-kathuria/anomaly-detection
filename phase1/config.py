# Phase 1 configuration

TIMEOUT_MS = 5000
MAX_LATENCY_MS = 60000

GROUP_KEYS = ["minute_ts", "api_id", "region"]

METRICS = [
    "request_count",
    "success_rate",
    "error_4xx_rate",
    "error_5xx_rate",
    "timeout_rate",
    "latency_p90",
    "latency_p99",
    "avg_request_size",
    "avg_response_size",
]
