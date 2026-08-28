from sqlalchemy.orm import Session

from . import models
from .schemas import DataRecordCreate


def create_record(
    db: Session,
    record: DataRecordCreate
):
    db_record = models.DataRecord(
        device_id=record.device_id,
        value=record.value,
        description=record.description
    )

    db.add(db_record)
    db.commit()
    db.refresh(db_record)

    return db_record