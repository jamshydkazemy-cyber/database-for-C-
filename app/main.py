from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from . import models
from .schemas import DataRecordCreate
from .crud import create_record


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="wather organization Data Server",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Server is running"
    }


@app.post("/api/data")
def add_data(
    record: DataRecordCreate,
    db: Session = Depends(get_db)
):
    new_record = create_record(db, record)

    return {
        "success": True,
        "id": new_record.id
    }