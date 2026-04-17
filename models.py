from database import Base
from sqlalchemy import Column, Integer, String, Float
class Bill(Base):
    __tablename__ = "bills"
    id = Column(Integer, primary_key=True, index=True)
    invoice_no = Column(Integer, unique=True)
    customer_name = Column(String)
    gauge_type = Column(String)
    size = Column(String)
    rate = Column(Float)         
    quantity = Column(Integer)         
    total_taxable = Column(Float)
    gst_rate = Column(Integer, default=18)
    cgst = Column(Float)
    sgst = Column(Float)
    total_amount = Column(Float)