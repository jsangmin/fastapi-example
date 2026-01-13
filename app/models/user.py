from sqlalchemy import Boolean, Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

from app.models.mixins import AuditMixin

class User(Base, AuditMixin):
    __tablename__ = "tb_user"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    # created_at/updated_at are provided by AuditMixin, removing duplicates if present
