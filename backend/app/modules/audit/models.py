"""Human-designed models for audit — ShopNexus."""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, JSON
from datetime import datetime, timezone
from app.core.database import Base

class AuditLog(Base):
    """AuditLog entity for audit domain."""
    __tablename__ = "audit_auditlog"
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(36), unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="active", index=True)
    metadata_json = Column(JSON, nullable=True)
    version = Column(Integer, default=1)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    def to_dict(self):
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "audit", "entity": "auditlog"}
    def soft_delete(self):
        self.is_deleted = True

class SecurityEvent(Base):
    """SecurityEvent entity for audit domain."""
    __tablename__ = "audit_securityevent"
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(36), unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="active", index=True)
    metadata_json = Column(JSON, nullable=True)
    version = Column(Integer, default=1)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    def to_dict(self):
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "audit", "entity": "securityevent"}
    def soft_delete(self):
        self.is_deleted = True

class DataRequest(Base):
    """DataRequest entity for audit domain."""
    __tablename__ = "audit_datarequest"
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(36), unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="active", index=True)
    metadata_json = Column(JSON, nullable=True)
    version = Column(Integer, default=1)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    def to_dict(self):
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "audit", "entity": "datarequest"}
    def soft_delete(self):
        self.is_deleted = True

class ComplianceReport(Base):
    """ComplianceReport entity for audit domain."""
    __tablename__ = "audit_compliancereport"
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(36), unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="active", index=True)
    metadata_json = Column(JSON, nullable=True)
    version = Column(Integer, default=1)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    def to_dict(self):
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "audit", "entity": "compliancereport"}
    def soft_delete(self):
        self.is_deleted = True

class ActorSession(Base):
    """ActorSession entity for audit domain."""
    __tablename__ = "audit_actorsession"
    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(36), unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="active", index=True)
    metadata_json = Column(JSON, nullable=True)
    version = Column(Integer, default=1)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    def to_dict(self):
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "audit", "entity": "actorsession"}
    def soft_delete(self):
        self.is_deleted = True
