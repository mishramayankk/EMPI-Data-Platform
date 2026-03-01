from include.db.connection import get_engine


def init_db():

    engine = get_engine()

    with engine.begin() as conn:

        conn.execute("""
        CREATE TABLE IF NOT EXISTS staging_patient(
            id SERIAL PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            gender TEXT,
            dob DATE,
            source TEXT,
            ingest_dt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS master_patient(
            empi TEXT,
            first_name TEXT,
            last_name TEXT,
            gender TEXT,
            dob DATE,
            source TEXT,
            ingest_dt TIMESTAMP,
            conflict_flag TEXT
        );
        """)

    print("DB Ready")