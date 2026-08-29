"""Pydantic schemas for promotions."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum

class StatusEnum(str, Enum):
    active = "active"
    inactive = "inactive"
    pending = "pending"
    archived = "archived"

class CouponBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class CouponCreate(CouponBase):
    pass

class CouponUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class CouponResponse(CouponBase):
    id: int
    uuid: Optional[str] = None

class PromotionBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class PromotionCreate(PromotionBase):
    pass

class PromotionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class PromotionResponse(PromotionBase):
    id: int
    uuid: Optional[str] = None

class DiscountRuleBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class DiscountRuleCreate(DiscountRuleBase):
    pass

class DiscountRuleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class DiscountRuleResponse(DiscountRuleBase):
    id: int
    uuid: Optional[str] = None

class CampaignBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class CampaignCreate(CampaignBase):
    pass

class CampaignUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class CampaignResponse(CampaignBase):
    id: int
    uuid: Optional[str] = None

class VoucherBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class VoucherCreate(VoucherBase):
    pass

class VoucherUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class VoucherResponse(VoucherBase):
    id: int
    uuid: Optional[str] = None
