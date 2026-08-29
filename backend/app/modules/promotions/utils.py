"""Utility functions for promotions."""
from typing import Dict, Any, List

def format_promotions_data(data: Dict[str, Any]) -> Dict[str, Any]:
    return {"formatted": True, "domain": "promotions", "data": data}

def validate_promotions_payload(payload: Dict[str, Any]) -> bool:
    return bool(payload and isinstance(payload, dict))
