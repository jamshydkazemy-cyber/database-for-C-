from pydantic import BaseModel


class DataRecordCreate(BaseModel):
    device_id: str
    value: float
    description: str | None = None


class DataRecordResponse(BaseModel):
    id: int
    device_id: str
    value: float
    description: str | None
    created_at: str