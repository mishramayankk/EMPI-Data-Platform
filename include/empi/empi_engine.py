import pandas as pd
from include.db.connection import get_engine


def run_empi():

    engine = get_engine()

    stage = pd.read_sql(
        "select * from staging_patient",
        engine
    )

    master = pd.read_sql(
        "select * from master_patient",
        engine
    )

    counter = 1
    if not master.empty:
        counter = (
            master["empi"]
            .str.replace("M", "")
            .astype(int)
            .max()
        ) + 1

    results = []

    for _, row in stage.iterrows():

        match = master[
            (master["dob"] == row["dob"]) &
            (master["gender"] == row["gender"]) &
            (master["last_name"].str.lower()
             == row["last_name"].lower())
        ]

        if not match.empty:
            empi = match.iloc[0]["empi"]
        else:
            empi = f"M{counter}"
            counter += 1

        results.append({
            "empi": empi,
            **row,
            "conflict_flag": "N"
        })

    pd.DataFrame(results).to_sql(
        "master_patient",
        engine,
        if_exists="append",
        index=False
    )

    print("EMPI Generated")