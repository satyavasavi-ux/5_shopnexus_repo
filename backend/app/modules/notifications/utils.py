"""Utility functions for notifications."""
from typing import Dict, Any, List

def format_notifications_data(data: Dict[str, Any]) -> Dict[str, Any]:
    return {"formatted": True, "domain": "notifications", "data": data}

def validate_notifications_payload(payload: Dict[str, Any]) -> bool:
    return bool(payload and isinstance(payload, dict))
