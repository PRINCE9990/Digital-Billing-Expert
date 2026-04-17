from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, database
import schemas
from pdf_gen import generate_invoice_pdf

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/generate-bill/", response_model=schemas.billResponse)
def create_bill(bill_in:schemas.billCreate, db:Session = Depends(get_db)):
    taxable_value = bill_in.rate * bill_in.quantity
    gst_amount = taxable_value * bill_in.gst_rate/100
    final_total = gst_amount + taxable_value
    # new_invoice = f"INV-{100 + db.query(models.Bill).count()+1}"
    new_invoice = 100 + db.query(models.Bill).count() + 1


    new_bill = models.Bill(
        invoice_no = new_invoice,
        customer_name = bill_in.customer_name,
        total_amount = final_total,
        gauge_type = bill_in.gauge_type,
        size = bill_in.size,
        quantity = bill_in.quantity,
        rate = bill_in.rate,
        cgst = gst_amount / 2,
        sgst = gst_amount / 2,
        gst_rate = bill_in.gst_rate,
        total_taxable = taxable_value
    )
    db.add(new_bill)
    db.commit()
    db.refresh(new_bill)
    generate_invoice_pdf(new_bill)
    return new_bill
