from sqlalchemy import Column, BigInteger, DateTime, String
from datetime import datetime
from app.db.base import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(BigInteger, primary_key=True, index=True)

    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)

    status = Column(String, default="active")

    created_at = Column(DateTime, default=datetime.utcnow)