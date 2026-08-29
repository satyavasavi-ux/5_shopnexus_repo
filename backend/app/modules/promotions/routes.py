"""FastAPI routes for promotions."""
from fastapi import APIRouter, HTTPException, Query, status
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter()

class GenericPayload(BaseModel):
    name: str = "sample"
    status: str = "active"

@router.get("/coupon", summary="List Coupon")
def list_coupon(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    items = [{"id": i, "name": f"coupon-{i}", "domain": "promotions"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size}

@router.post("/coupon", status_code=status.HTTP_201_CREATED, summary="Create Coupon")
def create_coupon(payload: GenericPayload):
    return {"id": 1, "name": payload.name, "status": "created", "entity": "coupon"}

@router.get("/coupon/{item_id}", summary="Get Coupon")
def get_coupon(item_id: int):
    if item_id <= 0: raise HTTPException(status_code=404, detail="Coupon not found")
    return {"id": item_id, "name": f"coupon-{item_id}", "domain": "promotions"}

@router.put("/coupon/{item_id}", summary="Update Coupon")
def update_coupon(item_id: int, payload: GenericPayload):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/coupon/{item_id}", summary="Delete Coupon")
def delete_coupon(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/promotion", summary="List Promotion")
def list_promotion(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    items = [{"id": i, "name": f"promotion-{i}", "domain": "promotions"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size}

@router.post("/promotion", status_code=status.HTTP_201_CREATED, summary="Create Promotion")
def create_promotion(payload: GenericPayload):
    return {"id": 1, "name": payload.name, "status": "created", "entity": "promotion"}

@router.get("/promotion/{item_id}", summary="Get Promotion")
def get_promotion(item_id: int):
    if item_id <= 0: raise HTTPException(status_code=404, detail="Promotion not found")
    return {"id": item_id, "name": f"promotion-{item_id}", "domain": "promotions"}

@router.put("/promotion/{item_id}", summary="Update Promotion")
def update_promotion(item_id: int, payload: GenericPayload):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/promotion/{item_id}", summary="Delete Promotion")
def delete_promotion(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/discountrule", summary="List DiscountRule")
def list_discountrule(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    items = [{"id": i, "name": f"discountrule-{i}", "domain": "promotions"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size}

@router.post("/discountrule", status_code=status.HTTP_201_CREATED, summary="Create DiscountRule")
def create_discountrule(payload: GenericPayload):
    return {"id": 1, "name": payload.name, "status": "created", "entity": "discountrule"}

@router.get("/discountrule/{item_id}", summary="Get DiscountRule")
def get_discountrule(item_id: int):
    if item_id <= 0: raise HTTPException(status_code=404, detail="DiscountRule not found")
    return {"id": item_id, "name": f"discountrule-{item_id}", "domain": "promotions"}

@router.put("/discountrule/{item_id}", summary="Update DiscountRule")
def update_discountrule(item_id: int, payload: GenericPayload):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/discountrule/{item_id}", summary="Delete DiscountRule")
def delete_discountrule(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/campaign", summary="List Campaign")
def list_campaign(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    items = [{"id": i, "name": f"campaign-{i}", "domain": "promotions"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size}

@router.post("/campaign", status_code=status.HTTP_201_CREATED, summary="Create Campaign")
def create_campaign(payload: GenericPayload):
    return {"id": 1, "name": payload.name, "status": "created", "entity": "campaign"}

@router.get("/campaign/{item_id}", summary="Get Campaign")
def get_campaign(item_id: int):
    if item_id <= 0: raise HTTPException(status_code=404, detail="Campaign not found")
    return {"id": item_id, "name": f"campaign-{item_id}", "domain": "promotions"}

@router.put("/campaign/{item_id}", summary="Update Campaign")
def update_campaign(item_id: int, payload: GenericPayload):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/campaign/{item_id}", summary="Delete Campaign")
def delete_campaign(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/voucher", summary="List Voucher")
def list_voucher(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
    items = [{"id": i, "name": f"voucher-{i}", "domain": "promotions"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size}

@router.post("/voucher", status_code=status.HTTP_201_CREATED, summary="Create Voucher")
def create_voucher(payload: GenericPayload):
    return {"id": 1, "name": payload.name, "status": "created", "entity": "voucher"}

@router.get("/voucher/{item_id}", summary="Get Voucher")
def get_voucher(item_id: int):
    if item_id <= 0: raise HTTPException(status_code=404, detail="Voucher not found")
    return {"id": item_id, "name": f"voucher-{item_id}", "domain": "promotions"}

@router.put("/voucher/{item_id}", summary="Update Voucher")
def update_voucher(item_id: int, payload: GenericPayload):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/voucher/{item_id}", summary="Delete Voucher")
def delete_voucher(item_id: int):
    return {"id": item_id, "deleted": True}
