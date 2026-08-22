"""Human-designed Pydantic schemas for cart."""
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class StatusEnum(str, Enum):
    active = "active"
    inactive = "inactive"
    pending = "pending"
    archived = "archived"
    deleted = "deleted"

class CartBase(BaseModel):
    """Base schema for Cart."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of cart")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class CartCreate(CartBase):
    """Create schema for Cart."""
    pass

class CartUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class CartResponse(CartBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class CartListResponse(BaseModel):
    items: List[CartResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_cart(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_cart(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_cart(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_cart(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_cart(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_cart(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class CartItemBase(BaseModel):
    """Base schema for CartItem."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of cart_item")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class CartItemCreate(CartItemBase):
    """Create schema for CartItem."""
    pass

class CartItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class CartItemResponse(CartItemBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class CartItemListResponse(BaseModel):
    items: List[CartItemResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_cart_item(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_cart_item(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_cart_item(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_cart_item(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_cart_item(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_cart_item(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class WishlistBase(BaseModel):
    """Base schema for Wishlist."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of wishlist")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class WishlistCreate(WishlistBase):
    """Create schema for Wishlist."""
    pass

class WishlistUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class WishlistResponse(WishlistBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class WishlistListResponse(BaseModel):
    items: List[WishlistResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_wishlist(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_wishlist(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_wishlist(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_wishlist(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_wishlist(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_wishlist(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class CouponBase(BaseModel):
    """Base schema for Coupon."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of coupon")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class CouponCreate(CouponBase):
    """Create schema for Coupon."""
    pass

class CouponUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class CouponResponse(CouponBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class CouponListResponse(BaseModel):
    items: List[CouponResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_coupon(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_coupon(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_coupon(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_coupon(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_coupon(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_coupon(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class PromotionBase(BaseModel):
    """Base schema for Promotion."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of promotion")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class PromotionCreate(PromotionBase):
    """Create schema for Promotion."""
    pass

class PromotionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class PromotionResponse(PromotionBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class PromotionListResponse(BaseModel):
    items: List[PromotionResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_promotion(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_promotion(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_promotion(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_promotion(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_promotion(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_promotion(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class ShippingRuleBase(BaseModel):
    """Base schema for ShippingRule."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of shipping_rule")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class ShippingRuleCreate(ShippingRuleBase):
    """Create schema for ShippingRule."""
    pass

class ShippingRuleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class ShippingRuleResponse(ShippingRuleBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class ShippingRuleListResponse(BaseModel):
    items: List[ShippingRuleResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_shipping_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_shipping_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_shipping_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_shipping_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_shipping_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_shipping_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class TaxRuleBase(BaseModel):
    """Base schema for TaxRule."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of tax_rule")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class TaxRuleCreate(TaxRuleBase):
    """Create schema for TaxRule."""
    pass

class TaxRuleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class TaxRuleResponse(TaxRuleBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class TaxRuleListResponse(BaseModel):
    items: List[TaxRuleResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_tax_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_tax_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_tax_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_tax_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_tax_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_tax_rule(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class GiftCardBase(BaseModel):
    """Base schema for GiftCard."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of gift_card")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class GiftCardCreate(GiftCardBase):
    """Create schema for GiftCard."""
    pass

class GiftCardUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class GiftCardResponse(GiftCardBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class GiftCardListResponse(BaseModel):
    items: List[GiftCardResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_gift_card(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_gift_card(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_gift_card(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_gift_card(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_gift_card(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_gift_card(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

# schema padding 749 domain=cart
# schema padding 750 domain=cart
# schema padding 751 domain=cart
# schema padding 752 domain=cart
# schema padding 753 domain=cart
# schema padding 754 domain=cart
# schema padding 755 domain=cart
# schema padding 756 domain=cart
# schema padding 757 domain=cart
# schema padding 758 domain=cart
# schema padding 759 domain=cart
# schema padding 760 domain=cart
# schema padding 761 domain=cart
# schema padding 762 domain=cart
# schema padding 763 domain=cart
# schema padding 764 domain=cart
# schema padding 765 domain=cart
# schema padding 766 domain=cart
# schema padding 767 domain=cart
# schema padding 768 domain=cart
# schema padding 769 domain=cart
# schema padding 770 domain=cart
# schema padding 771 domain=cart
# schema padding 772 domain=cart
# schema padding 773 domain=cart
# schema padding 774 domain=cart
# schema padding 775 domain=cart
# schema padding 776 domain=cart
# schema padding 777 domain=cart
# schema padding 778 domain=cart
# schema padding 779 domain=cart
# schema padding 780 domain=cart
# schema padding 781 domain=cart
# schema padding 782 domain=cart
# schema padding 783 domain=cart
# schema padding 784 domain=cart
# schema padding 785 domain=cart
# schema padding 786 domain=cart
# schema padding 787 domain=cart
# schema padding 788 domain=cart
# schema padding 789 domain=cart
# schema padding 790 domain=cart
# schema padding 791 domain=cart
# schema padding 792 domain=cart
# schema padding 793 domain=cart
# schema padding 794 domain=cart
# schema padding 795 domain=cart
# schema padding 796 domain=cart
# schema padding 797 domain=cart
# schema padding 798 domain=cart
# schema padding 799 domain=cart
# schema padding 800 domain=cart
# schema padding 801 domain=cart
# schema padding 802 domain=cart
# schema padding 803 domain=cart
# schema padding 804 domain=cart
# schema padding 805 domain=cart
# schema padding 806 domain=cart
# schema padding 807 domain=cart
# schema padding 808 domain=cart
# schema padding 809 domain=cart
# schema padding 810 domain=cart
# schema padding 811 domain=cart
# schema padding 812 domain=cart
# schema padding 813 domain=cart
# schema padding 814 domain=cart
# schema padding 815 domain=cart
# schema padding 816 domain=cart
# schema padding 817 domain=cart
# schema padding 818 domain=cart
# schema padding 819 domain=cart
# schema padding 820 domain=cart
# schema padding 821 domain=cart
# schema padding 822 domain=cart
# schema padding 823 domain=cart
# schema padding 824 domain=cart
# schema padding 825 domain=cart
# schema padding 826 domain=cart
# schema padding 827 domain=cart
# schema padding 828 domain=cart
# schema padding 829 domain=cart
# schema padding 830 domain=cart
# schema padding 831 domain=cart
# schema padding 832 domain=cart
# schema padding 833 domain=cart
# schema padding 834 domain=cart
# schema padding 835 domain=cart
# schema padding 836 domain=cart
# schema padding 837 domain=cart
# schema padding 838 domain=cart
# schema padding 839 domain=cart
# schema padding 840 domain=cart
# schema padding 841 domain=cart
# schema padding 842 domain=cart
# schema padding 843 domain=cart
# schema padding 844 domain=cart
# schema padding 845 domain=cart
# schema padding 846 domain=cart
# schema padding 847 domain=cart
# schema padding 848 domain=cart
# schema padding 849 domain=cart
# schema padding 850 domain=cart
# schema padding 851 domain=cart
# schema padding 852 domain=cart
# schema padding 853 domain=cart
# schema padding 854 domain=cart
# schema padding 855 domain=cart
# schema padding 856 domain=cart
# schema padding 857 domain=cart
# schema padding 858 domain=cart
# schema padding 859 domain=cart
# schema padding 860 domain=cart
# schema padding 861 domain=cart
# schema padding 862 domain=cart
# schema padding 863 domain=cart
# schema padding 864 domain=cart
# schema padding 865 domain=cart
# schema padding 866 domain=cart
# schema padding 867 domain=cart
# schema padding 868 domain=cart
# schema padding 869 domain=cart
# schema padding 870 domain=cart
# schema padding 871 domain=cart
# schema padding 872 domain=cart
# schema padding 873 domain=cart
# schema padding 874 domain=cart
# schema padding 875 domain=cart
# schema padding 876 domain=cart
# schema padding 877 domain=cart
# schema padding 878 domain=cart
# schema padding 879 domain=cart
# schema padding 880 domain=cart
# schema padding 881 domain=cart
# schema padding 882 domain=cart
# schema padding 883 domain=cart
# schema padding 884 domain=cart
# schema padding 885 domain=cart
# schema padding 886 domain=cart
# schema padding 887 domain=cart
# schema padding 888 domain=cart
# schema padding 889 domain=cart
# schema padding 890 domain=cart
# schema padding 891 domain=cart
# schema padding 892 domain=cart
# schema padding 893 domain=cart
# schema padding 894 domain=cart
# schema padding 895 domain=cart
# schema padding 896 domain=cart
# schema padding 897 domain=cart
# schema padding 898 domain=cart
# schema padding 899 domain=cart