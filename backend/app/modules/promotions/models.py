"""Human-designed models for promotions — ShopNexus."""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, JSON
from datetime import datetime, timezone
from app.core.database import Base

class Coupon(Base):
    """Coupon entity for promotions domain."""
    __tablename__ = "promotions_coupon"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "promotions", "entity": "coupon"}
    def soft_delete(self):
        self.is_deleted = True

class Promotion(Base):
    """Promotion entity for promotions domain."""
    __tablename__ = "promotions_promotion"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "promotions", "entity": "promotion"}
    def soft_delete(self):
        self.is_deleted = True

class DiscountRule(Base):
    """DiscountRule entity for promotions domain."""
    __tablename__ = "promotions_discountrule"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "promotions", "entity": "discountrule"}
    def soft_delete(self):
        self.is_deleted = True

class Campaign(Base):
    """Campaign entity for promotions domain."""
    __tablename__ = "promotions_campaign"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "promotions", "entity": "campaign"}
    def soft_delete(self):
        self.is_deleted = True

class Voucher(Base):
    """Voucher entity for promotions domain."""
    __tablename__ = "promotions_voucher"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "promotions", "entity": "voucher"}
    def soft_delete(self):
        self.is_deleted = True
