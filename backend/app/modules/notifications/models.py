"""Human-designed models for notifications — ShopNexus."""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, JSON
from datetime import datetime, timezone
from app.core.database import Base

class Notification(Base):
    """Notification entity for notifications domain."""
    __tablename__ = "notifications_notification"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "notifications", "entity": "notification"}
    def soft_delete(self):
        self.is_deleted = True

class Template(Base):
    """Template entity for notifications domain."""
    __tablename__ = "notifications_template"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "notifications", "entity": "template"}
    def soft_delete(self):
        self.is_deleted = True

class Channel(Base):
    """Channel entity for notifications domain."""
    __tablename__ = "notifications_channel"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "notifications", "entity": "channel"}
    def soft_delete(self):
        self.is_deleted = True

class Preference(Base):
    """Preference entity for notifications domain."""
    __tablename__ = "notifications_preference"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "notifications", "entity": "preference"}
    def soft_delete(self):
        self.is_deleted = True

class Recipient(Base):
    """Recipient entity for notifications domain."""
    __tablename__ = "notifications_recipient"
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
        return {"id": self.id, "name": self.name, "status": self.status, "domain": "notifications", "entity": "recipient"}
    def soft_delete(self):
        self.is_deleted = True
