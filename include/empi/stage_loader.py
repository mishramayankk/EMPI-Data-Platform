import pandas as pd
from include.db.connection import get_engine


def load_stage():

    engine = get_engine()

    df = pd.read_csv(
        "/usr/local/airflow/data/patients.csv"
    )

    df.to_sql(
        "staging_patient",
        engine,
        if_exists="append",
        index=False
    )

    print("Staging Loaded")