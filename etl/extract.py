import json
import logging
from pathlib import Path
from typing import Iterator, Dict, Any

logger = logging.getLogger("uae_etl")

RAW_DATA_DIR = Path("data/raw")

def extract_raw_data() -> Iterator[Dict[str, Any]]:
    """
    Iterate over all JSON files in data/raw and yield individual listings.
    TODO: Implement state tracking to avoid re-processing files.
    """
    files = list(RAW_DATA_DIR.rglob("*.json"))
    logger.info(f"Found {len(files)} raw data files")
    
    for file_path in files:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                
            source = data.get("source", "unknown")
            fetched_at = data.get("fetched_at")
            listings = data.get("data", {}).get("listings", []) or data.get("listings", []) # Handle both formats if any
            
            # Normalize structure if 'data' wrapper exists or not
            if isinstance(data.get("data"), list):
                 listings = data.get("data")
            
            for item in listings:
                item["source"] = source
                item["fetched_at"] = fetched_at
                yield item
                
        except Exception as e:
            logger.error(f"Failed to process {file_path}: {e}")
