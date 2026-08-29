"""Utility functions for shipping."""
from typing import Dict, Any, List

def format_shipping_data(data: Dict[str, Any]) -> Dict[str, Any]:
    return {"formatted": True, "domain": "shipping", "data": data}

def validate_shipping_payload(payload: Dict[str, Any]) -> bool:
    return bool(payload and isinstance(payload, dict))
