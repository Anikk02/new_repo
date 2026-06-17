from sqlalchemy import Column, BigInteger, String, DateTime, ForeignKey, Boolean, Integer
from datetime import datetime
from app.db.base import Base


class APIKey(Base):
    __tablename__ = "api_keys"

    id = Column(BigInteger, primary_key=True, index=True)

    # 🔐 Store ONLY hashed key
    key_hash = Column(String, unique=True, index=True, nullable=False)

    # 🔗 Owner (CRITICAL)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)

    # 🟢 Status
    is_active = Column(Boolean, default=True)

    # 📅 Metadata
    created_at = Column(DateTime, default=datetime.utcnow)