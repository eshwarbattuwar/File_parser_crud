import time, pandas as pd
from sqlalchemy.orm import Session
from .crud import update_file_status

def parse_file(db: Session, file_id: str, filepath: str):
    try:
        # Update to processing
        update_file_status(db, file_id, "processing", progress=10)

        # Simulate parsing
        df = pd.read_csv(filepath)  # Example for CSV
        data_json = df.to_json(orient="records")

        # Simulate progress steps
        for p in [30, 60, 90]:
            time.sleep(1)
            update_file_status(db, file_id, "processing", progress=p)

        update_file_status(db, file_id, "ready", progress=100, content=data_json)

    except Exception:
        update_file_status(db, file_id, "failed", progress=0)
