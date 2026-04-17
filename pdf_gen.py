from fpdf import FPDF
import os

def generate_invoice_pdf(bill):
    # Agar invoices folder nahi hai toh bana do
    if not os.path.exists("invoices"):
        os.makedirs("invoices")

    pdf = FPDF()
    pdf.add_page()
    
    # 1. Header (Company Name)
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="DIGITAL BILLING EXPERT", ln=True, align='C')
    pdf.ln(10)
    
    # 2. Invoice Details
    pdf.set_font("Arial", size=12)
    pdf.cell(100, 10, txt=f"Invoice No: {bill.invoice_no}")
    pdf.cell(100, 10, txt=f"Customer: {bill.customer_name}", ln=True, align='R')
    pdf.ln(5)
    
    # 3. Table Header (Sancha)
    pdf.set_fill_color(200, 220, 255) # Light Blue Color
    pdf.cell(60, 10, "Gauge Type", border=1, fill=True)
    pdf.cell(30, 10, "Size", border=1, fill=True)
    pdf.cell(20, 10, "Qty", border=1, fill=True)
    pdf.cell(30, 10, "Rate", border=1, fill=True)
    pdf.cell(40, 10, "Total", border=1, fill=True, ln=True)
    
    # 4. Table Body (Asli Data)
    pdf.set_font("Arial", size=10)
    pdf.cell(60, 10, bill.gauge_type, border=1)
    pdf.cell(30, 10, bill.size, border=1)
    pdf.cell(20, 10, str(bill.quantity), border=1)
    pdf.cell(30, 10, str(bill.rate), border=1)
    pdf.cell(40, 10, f"{bill.total_amount:.2f}", border=1, ln=True)
    
    # 5. GST Calculations
    pdf.ln(10)
    pdf.cell(150, 10, "CGST (9%):", align='R')
    pdf.cell(40, 10, f"{bill.cgst:.2f}", ln=True, align='R')
    pdf.cell(150, 10, "SGST (9%):", align='R')
    pdf.cell(40, 10, f"{bill.sgst:.2f}", ln=True, align='R')
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(150, 10, "Grand Total:", align='R')
    pdf.cell(40, 10, f"{bill.total_amount:.2f}", ln=True, align='R')
    
    # PDF Save Path
    file_path = f"invoices/INV_{bill.invoice_no}.pdf"
    pdf.output(file_path)
    return file_path