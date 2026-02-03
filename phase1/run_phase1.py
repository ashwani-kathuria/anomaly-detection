from phase1.load_data import load_csv
from phase1.feature_engineering import add_derived_features
from phase1.aggregate_metrics import aggregate_minute_metrics
from phase1.quality_checks import run_quality_checks

INPUT_PATH = "data/gateway_raw.csv"
OUTPUT_PATH = "output/phase1_minute_metrics.csv"

def main():
    df = load_csv(INPUT_PATH)
    df = add_derived_features(df)

    agg = aggregate_minute_metrics(df)
    run_quality_checks(agg)

    agg.to_csv(OUTPUT_PATH, index=False)
    print(f"Phase 1 output written to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
