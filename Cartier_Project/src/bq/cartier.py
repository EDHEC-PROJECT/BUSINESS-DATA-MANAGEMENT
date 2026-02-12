import os
from google.cloud import bigquery

def get_cartier_data():

    project_id = os.getenv("PROJECT_ID")

    client = bigquery.Client(project=project_id)

    query = """
    SELECT
        brand,
        price,
        currency,
        life_span_date
    FROM FROM `verdant-doodad-487014-a8.luxurydata2502.price-monitoring-2022`
    WHERE brand = 'Cartier'
    LIMIT 50
    """

    df = client.query(query).to_dataframe()

    return df.to_dict(orient="records")
