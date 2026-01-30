import json
import os
from datetime import datetime
from pathlib import Path
from .logging import logger

DATA_DIR = Path("data/raw")

def save_raw_data(site: str, data: dict):
    """
    Save raw data to append-only JSON file.
    Format: data/raw/{site}/{timestamp}.json
    """
    try:
        site_dir = DATA_DIR / site
        site_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        file_path = site_dir / f"{timestamp}.json"
        
        # Add metadata
        record = {
            "fetched_at": datetime.utcnow().isoformat(),
            "source": site,
            "data": data
        }
        
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(record, f, ensure_ascii=False, indent=2)
            
        logger.info(f"Saved raw data to {file_path}")
        return str(file_path)
    except Exception as e:
        logger.error(f"Failed to save raw data: {e}")
        raise
