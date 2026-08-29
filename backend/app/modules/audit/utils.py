"""Utility functions for audit."""
from typing import Dict, Any, List

def format_audit_data(data: Dict[str, Any]) -> Dict[str, Any]:
    return {"formatted": True, "domain": "audit", "data": data}

def validate_audit_payload(payload: Dict[str, Any]) -> bool:
    return bool(payload and isinstance(payload, dict))
