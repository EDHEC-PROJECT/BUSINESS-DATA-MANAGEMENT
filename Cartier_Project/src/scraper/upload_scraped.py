import os
from src.scraper.cartier_scraper import CartierScraper
from src.bq.upload import upload_dataframe

def env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise ValueError(f"Missing env var: {name}")
    return v

def main():
    project_id = env("GCP_PROJECT_ID")
    dataset_id = env("SOURCE_DATASET_ID")

    scraper = CartierScraper()
    scraper.create_mock_data(n_products=100)
    df = scraper.to_dataframe()

    upload_dataframe(
        project_id=project_id,
        dataset_id=dataset_id,
        table_id="cartier_scraped_products",
        df=df,
        write_disposition="WRITE_TRUNCATE"
    )

    print("Scraped data uploaded to BigQuery.")

if __name__ == "__main__":
    main()
