"""Pydantic schemas for recommendations."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum

class StatusEnum(str, Enum):
    active = "active"
    inactive = "inactive"
    pending = "pending"
    archived = "archived"

class RecommendationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class RecommendationCreate(RecommendationBase):
    pass

class RecommendationUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class RecommendationResponse(RecommendationBase):
    id: int
    uuid: Optional[str] = None

class SimilarityScoreBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class SimilarityScoreCreate(SimilarityScoreBase):
    pass

class SimilarityScoreUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class SimilarityScoreResponse(SimilarityScoreBase):
    id: int
    uuid: Optional[str] = None

class UserPreferenceBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class UserPreferenceCreate(UserPreferenceBase):
    pass

class UserPreferenceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class UserPreferenceResponse(UserPreferenceBase):
    id: int
    uuid: Optional[str] = None

class TrendingItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class TrendingItemCreate(TrendingItemBase):
    pass

class TrendingItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class TrendingItemResponse(TrendingItemBase):
    id: int
    uuid: Optional[str] = None

class AssociationRuleBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class AssociationRuleCreate(AssociationRuleBase):
    pass

class AssociationRuleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class AssociationRuleResponse(AssociationRuleBase):
    id: int
    uuid: Optional[str] = None
