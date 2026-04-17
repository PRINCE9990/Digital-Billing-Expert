from pydantic import BaseModel
from typing import Optional

class billCreate(BaseModel):
    customer_name: str
    size: str
    quantity: int
    gauge_type :str
    rate : float
    gst_rate: Optional[float] = 18.0

class billResponse(BaseModel):
    id: int
    invoice_no:int
    customer_name: str
    size: str
    quantity: int
    rate : float
    gauge_type :str
    cgst: Optional[float] = 0.0
    sgst: Optional[float] = 0.0
    total_amount: float

    class Config:
        from_attributes = True