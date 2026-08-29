"""Utility functions for recommendations."""
from typing import Dict, Any, List

def format_recommendations_data(data: Dict[str, Any]) -> Dict[str, Any]:
    return {"formatted": True, "domain": "recommendations", "data": data}

def validate_recommendations_payload(payload: Dict[str, Any]) -> bool:
    return bool(payload and isinstance(payload, dict))
