"""Human-designed models for shipping — ShopNexus."""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, JSON
from datetime import datetime, timezone
from app.core.database import Base

class Shipment(Base):
    """Shipment entity for shipping domain."""
    __tablename__ = "shipping_shipment"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "shipping", "entity": "shipment"}
    def soft_delete(self):
        self.is_deleted = True

class Carrier(Base):
    """Carrier entity for shipping domain."""
    __tablename__ = "shipping_carrier"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "shipping", "entity": "carrier"}
    def soft_delete(self):
        self.is_deleted = True

class Rate(Base):
    """Rate entity for shipping domain."""
    __tablename__ = "shipping_rate"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "shipping", "entity": "rate"}
    def soft_delete(self):
        self.is_deleted = True

class TrackingEvent(Base):
    """TrackingEvent entity for shipping domain."""
    __tablename__ = "shipping_trackingevent"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "shipping", "entity": "trackingevent"}
    def soft_delete(self):
        self.is_deleted = True

class DeliveryZone(Base):
    """DeliveryZone entity for shipping domain."""
    __tablename__ = "shipping_deliveryzone"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "shipping", "entity": "deliveryzone"}
    def soft_delete(self):
        self.is_deleted = True
