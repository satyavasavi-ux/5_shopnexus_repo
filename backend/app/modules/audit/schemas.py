"""Pydantic schemas for audit."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum

class StatusEnum(str, Enum):
    active = "active"
    inactive = "inactive"
    pending = "pending"
    archived = "archived"

class AuditLogBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class AuditLogCreate(AuditLogBase):
    pass

class AuditLogUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class AuditLogResponse(AuditLogBase):
    id: int
    uuid: Optional[str] = None

class SecurityEventBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class SecurityEventCreate(SecurityEventBase):
    pass

class SecurityEventUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class SecurityEventResponse(SecurityEventBase):
    id: int
    uuid: Optional[str] = None

class DataRequestBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class DataRequestCreate(DataRequestBase):
    pass

class DataRequestUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class DataRequestResponse(DataRequestBase):
    id: int
    uuid: Optional[str] = None

class ComplianceReportBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class ComplianceReportCreate(ComplianceReportBase):
    pass

class ComplianceReportUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class ComplianceReportResponse(ComplianceReportBase):
    id: int
    uuid: Optional[str] = None

class ActorSessionBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None

class ActorSessionCreate(ActorSessionBase):
    pass

class ActorSessionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

class ActorSessionResponse(ActorSessionBase):
    id: int
    uuid: Optional[str] = None
