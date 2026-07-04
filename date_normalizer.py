import re
from datetime import datetime
from typing import Union, Optional

def normalize_date(value: Union[str, int, float, None]) -> Optional[str]:
    """
    Normalize common date formats to ISO format (YYYY-MM-DD).
    
    Supports:
    - MM/DD/YYYY or M/D/YYYY
    - DD/MM/YYYY or D/M/YYYY
    - YYYY-MM-DD
    - M/D/YY or MM/DD/YY
    - DD-MM-YYYY
    """
    if value is None:
        return None
    
    # Convert to string
    if isinstance(value, (int, float)):
        value = str(value)
    
    if not isinstance(value, str):
        return None
    
    original = value.strip()
    if not original:
        return None
    
    # Try multiple date formats
    formats = [
        (r'^(\d{1,2})/(\d{1,2})/(\d{4})$', 'MM/DD/YYYY', lambda m: f"{m.group(3)}-{m.group(1).zfill(2)}-{m.group(2).zfill(2)}"),
        (r'^(\d{1,2})/(\d{1,2})/(\d{2})$', 'MM/DD/YY', lambda m: f"20{m.group(3)}-{m.group(1).zfill(2)}-{m.group(2).zfill(2)}"),
        (r'^(\d{4})-(\d{2})-(\d{2})$', 'YYYY-MM-DD', lambda m: f"{m.group(1)}-{m.group(2)}-{m.group(3)}"),
        (r'^(\d{1,2})-(\d{1,2})-(\d{4})$', 'DD-MM-YYYY', lambda m: f"{m.group(3)}-{m.group(2).zfill(2)}-{m.group(1).zfill(2)}"),
        (r'^(\d{1,2})\.(\d{1,2})\.(\d{4})$', 'DD.MM.YYYY', lambda m: f"{m.group(3)}-{m.group(2).zfill(2)}-{m.group(1).zfill(2)}"),
    ]
    
    for pattern, name, replacer in formats:
        match = re.match(pattern, original)
        if match:
            iso_date = replacer(match)
            # Validate the date
            try:
                datetime.strptime(iso_date, '%Y-%m-%d')
                return iso_date
            except ValueError:
                # Invalid date (e.g., Feb 30)
                return None
    
    return None

def normalize_dates_in_list(data: list) -> list:
    """Normalize dates in a list."""
    return [normalize_date(item) if isinstance(item, (str, int, float)) else item for item in data]

def normalize_dates_in_dict(data: dict, keys: list = None) -> dict:
    """Normalize dates in a dictionary, optionally only for specific keys."""
    result = data.copy()
    target_keys = keys or list(data.keys())
    
    for key in target_keys:
        if key in data:
            if isinstance(data[key], list):
                result[key] = normalize_dates_in_list(data[key])
            elif isinstance(data[key], str):
                result[key] = normalize_date(data[key])
    
    return result