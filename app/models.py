from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from .database import Base


class DataRecord(Base):
    __tablename__ = "data_records"

    id = Column(Integer, primary_key=True, index=True)

    device_id = Column(String, nullable=False, index=True)

    value = Column(Float, nullable=False)

    description = Column(String, nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )