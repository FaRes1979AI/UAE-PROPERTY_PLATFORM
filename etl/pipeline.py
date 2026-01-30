import logging
from .extract import extract_raw_data
from .transform import transform_listing
from .load import load_batch
from .validators import NormalizedProperty

# Setup logger
logger = logging.getLogger("uae_etl")
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(handler)
logger.setLevel(logging.INFO)

BATCH_SIZE = 100

def run_pipeline():
    logger.info("Starting ETL Pipeline...")
    
    batch = []
    count = 0
    
    for raw_item in extract_raw_data():
        transformed = transform_listing(raw_item)
        if transformed:
            batch.append(transformed)
            
        if len(batch) >= BATCH_SIZE:
            load_batch(batch)
            count += len(batch)
            batch = []
            
    if batch:
        load_batch(batch)
        count += len(batch)
        
    logger.info(f"ETL completed. Processed {count} records.")

if __name__ == "__main__":
    run_pipeline()
