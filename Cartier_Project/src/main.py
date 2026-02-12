import os
from datetime import datetime

import pandas as pd

from src.bq.query import fetch_prices
from src.bq.upload import create_dataset, upload_dataframe
from src.fx.exchange_rates import fetch_exchange_rates
from src.ml.preprocess import clean_and_prepare
from src.ml.train import train_and_evaluate, save_model


def env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise ValueError(f"Missing required env var: {name}")
    return v


def main() -> None:
    project_id = env("GCP_PROJECT_ID")
    dataset_id = env("SOURCE_DATASET_ID")
    table_id = env("SOURCE_TABLE_ID")
    location = env("BQ_LOCATION")
    fx_api_url = env("FX_API_URL")

    print("=== 1) Fetching data from BigQuery ===")
    df_raw = fetch_prices(
        project_id=project_id,
        dataset_id=dataset_id,
        table_id=table_id,
        limit=1000,
    )

    print(df_raw.head())
    print(f"Rows: {len(df_raw)}")

    print("=== 2) Cleaning + feature engineering ===")
    df_clean, X, y, feature_names = clean_and_prepare(df_raw)

    print("=== 3) Train ML model ===")
    model, metrics = train_and_evaluate(X, y)
    print("Metrics:", metrics)

    model_path = "/app/models/model.joblib"
    save_model(model, model_path)

    print("=== 4) Create dataset + upload cleaned data ===")
    target_dataset_id = "luxurydata2502"

    create_dataset(
        project_id=project_id,
        dataset_id=target_dataset_id,
        location=location
    )

    upload_dataframe(
        project_id=project_id,
        dataset_id=target_dataset_id,
        table_id="cleaned_prices",
        df=df_clean,
        write_disposition="WRITE_TRUNCATE",
    )

    print("=== 5) Upload FX rates ===")
    df_fx = fetch_exchange_rates(fx_api_url)

    upload_dataframe(
        project_id=project_id,
        dataset_id=target_dataset_id,
        table_id="fx_rates_eur",
        df=df_fx,
        write_disposition="WRITE_TRUNCATE",
    )

    print("=== DONE ✅ ===")


if __name__ == "__main__":
    main()