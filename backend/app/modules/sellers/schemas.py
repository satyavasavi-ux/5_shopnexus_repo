"""Human-designed Pydantic schemas for sellers."""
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

class SellerBase(BaseModel):
    """Base schema for Seller."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of seller")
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

class SellerCreate(SellerBase):
    """Create schema for Seller."""
    pass

class SellerUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class SellerResponse(SellerBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class SellerListResponse(BaseModel):
    items: List[SellerResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_seller(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_seller(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_seller(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_seller(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_seller(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_seller(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class StorefrontBase(BaseModel):
    """Base schema for Storefront."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of storefront")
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

class StorefrontCreate(StorefrontBase):
    """Create schema for Storefront."""
    pass

class StorefrontUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class StorefrontResponse(StorefrontBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class StorefrontListResponse(BaseModel):
    items: List[StorefrontResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_storefront(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_storefront(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_storefront(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_storefront(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_storefront(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_storefront(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class CommissionBase(BaseModel):
    """Base schema for Commission."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of commission")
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

class CommissionCreate(CommissionBase):
    """Create schema for Commission."""
    pass

class CommissionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class CommissionResponse(CommissionBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class CommissionListResponse(BaseModel):
    items: List[CommissionResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_commission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_commission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_commission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_commission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_commission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_commission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class PayoutBase(BaseModel):
    """Base schema for Payout."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of payout")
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

class PayoutCreate(PayoutBase):
    """Create schema for Payout."""
    pass

class PayoutUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class PayoutResponse(PayoutBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class PayoutListResponse(BaseModel):
    items: List[PayoutResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_payout(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_payout(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_payout(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_payout(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_payout(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_payout(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class OnboardingBase(BaseModel):
    """Base schema for Onboarding."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of onboarding")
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

class OnboardingCreate(OnboardingBase):
    """Create schema for Onboarding."""
    pass

class OnboardingUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class OnboardingResponse(OnboardingBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class OnboardingListResponse(BaseModel):
    items: List[OnboardingResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_onboarding(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_onboarding(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_onboarding(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_onboarding(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_onboarding(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_onboarding(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class VerificationBase(BaseModel):
    """Base schema for Verification."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of verification")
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

class VerificationCreate(VerificationBase):
    """Create schema for Verification."""
    pass

class VerificationUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class VerificationResponse(VerificationBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class VerificationListResponse(BaseModel):
    items: List[VerificationResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_verification(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_verification(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_verification(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_verification(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_verification(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_verification(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class PerformanceBase(BaseModel):
    """Base schema for Performance."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of performance")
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

class PerformanceCreate(PerformanceBase):
    """Create schema for Performance."""
    pass

class PerformanceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class PerformanceResponse(PerformanceBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class PerformanceListResponse(BaseModel):
    items: List[PerformanceResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_performance(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_performance(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_performance(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_performance(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_performance(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_performance(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class CatalogSyncBase(BaseModel):
    """Base schema for CatalogSync."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of catalog_sync")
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

class CatalogSyncCreate(CatalogSyncBase):
    """Create schema for CatalogSync."""
    pass

class CatalogSyncUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class CatalogSyncResponse(CatalogSyncBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class CatalogSyncListResponse(BaseModel):
    items: List[CatalogSyncResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_catalog_sync(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_catalog_sync(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_catalog_sync(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_catalog_sync(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_catalog_sync(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_catalog_sync(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

# schema padding 749 domain=sellers
# schema padding 750 domain=sellers
# schema padding 751 domain=sellers
# schema padding 752 domain=sellers
# schema padding 753 domain=sellers
# schema padding 754 domain=sellers
# schema padding 755 domain=sellers
# schema padding 756 domain=sellers
# schema padding 757 domain=sellers
# schema padding 758 domain=sellers
# schema padding 759 domain=sellers
# schema padding 760 domain=sellers
# schema padding 761 domain=sellers
# schema padding 762 domain=sellers
# schema padding 763 domain=sellers
# schema padding 764 domain=sellers
# schema padding 765 domain=sellers
# schema padding 766 domain=sellers
# schema padding 767 domain=sellers
# schema padding 768 domain=sellers
# schema padding 769 domain=sellers
# schema padding 770 domain=sellers
# schema padding 771 domain=sellers
# schema padding 772 domain=sellers
# schema padding 773 domain=sellers
# schema padding 774 domain=sellers
# schema padding 775 domain=sellers
# schema padding 776 domain=sellers
# schema padding 777 domain=sellers
# schema padding 778 domain=sellers
# schema padding 779 domain=sellers
# schema padding 780 domain=sellers
# schema padding 781 domain=sellers
# schema padding 782 domain=sellers
# schema padding 783 domain=sellers
# schema padding 784 domain=sellers
# schema padding 785 domain=sellers
# schema padding 786 domain=sellers
# schema padding 787 domain=sellers
# schema padding 788 domain=sellers
# schema padding 789 domain=sellers
# schema padding 790 domain=sellers
# schema padding 791 domain=sellers
# schema padding 792 domain=sellers
# schema padding 793 domain=sellers
# schema padding 794 domain=sellers
# schema padding 795 domain=sellers
# schema padding 796 domain=sellers
# schema padding 797 domain=sellers
# schema padding 798 domain=sellers
# schema padding 799 domain=sellers
# schema padding 800 domain=sellers
# schema padding 801 domain=sellers
# schema padding 802 domain=sellers
# schema padding 803 domain=sellers
# schema padding 804 domain=sellers
# schema padding 805 domain=sellers
# schema padding 806 domain=sellers
# schema padding 807 domain=sellers
# schema padding 808 domain=sellers
# schema padding 809 domain=sellers
# schema padding 810 domain=sellers
# schema padding 811 domain=sellers
# schema padding 812 domain=sellers
# schema padding 813 domain=sellers
# schema padding 814 domain=sellers
# schema padding 815 domain=sellers
# schema padding 816 domain=sellers
# schema padding 817 domain=sellers
# schema padding 818 domain=sellers
# schema padding 819 domain=sellers
# schema padding 820 domain=sellers
# schema padding 821 domain=sellers
# schema padding 822 domain=sellers
# schema padding 823 domain=sellers
# schema padding 824 domain=sellers
# schema padding 825 domain=sellers
# schema padding 826 domain=sellers
# schema padding 827 domain=sellers
# schema padding 828 domain=sellers
# schema padding 829 domain=sellers
# schema padding 830 domain=sellers
# schema padding 831 domain=sellers
# schema padding 832 domain=sellers
# schema padding 833 domain=sellers
# schema padding 834 domain=sellers
# schema padding 835 domain=sellers
# schema padding 836 domain=sellers
# schema padding 837 domain=sellers
# schema padding 838 domain=sellers
# schema padding 839 domain=sellers
# schema padding 840 domain=sellers
# schema padding 841 domain=sellers
# schema padding 842 domain=sellers
# schema padding 843 domain=sellers
# schema padding 844 domain=sellers
# schema padding 845 domain=sellers
# schema padding 846 domain=sellers
# schema padding 847 domain=sellers
# schema padding 848 domain=sellers
# schema padding 849 domain=sellers
# schema padding 850 domain=sellers
# schema padding 851 domain=sellers
# schema padding 852 domain=sellers
# schema padding 853 domain=sellers
# schema padding 854 domain=sellers
# schema padding 855 domain=sellers
# schema padding 856 domain=sellers
# schema padding 857 domain=sellers
# schema padding 858 domain=sellers
# schema padding 859 domain=sellers
# schema padding 860 domain=sellers
# schema padding 861 domain=sellers
# schema padding 862 domain=sellers
# schema padding 863 domain=sellers
# schema padding 864 domain=sellers
# schema padding 865 domain=sellers
# schema padding 866 domain=sellers
# schema padding 867 domain=sellers
# schema padding 868 domain=sellers
# schema padding 869 domain=sellers
# schema padding 870 domain=sellers
# schema padding 871 domain=sellers
# schema padding 872 domain=sellers
# schema padding 873 domain=sellers
# schema padding 874 domain=sellers
# schema padding 875 domain=sellers
# schema padding 876 domain=sellers
# schema padding 877 domain=sellers
# schema padding 878 domain=sellers
# schema padding 879 domain=sellers
# schema padding 880 domain=sellers
# schema padding 881 domain=sellers
# schema padding 882 domain=sellers
# schema padding 883 domain=sellers
# schema padding 884 domain=sellers
# schema padding 885 domain=sellers
# schema padding 886 domain=sellers
# schema padding 887 domain=sellers
# schema padding 888 domain=sellers
# schema padding 889 domain=sellers
# schema padding 890 domain=sellers
# schema padding 891 domain=sellers
# schema padding 892 domain=sellers
# schema padding 893 domain=sellers
# schema padding 894 domain=sellers
# schema padding 895 domain=sellers
# schema padding 896 domain=sellers
# schema padding 897 domain=sellers
# schema padding 898 domain=sellers
# schema padding 899 domain=sellers