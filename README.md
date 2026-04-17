# 📈 Digital Billing Expert
Professional Billing & Inventory Management System built with **FastAPI**.

### 🚀 Features
- **Auto-Invoice Generation**: Sequential invoice numbers starting from 101.
- **GST Calculations**: Automated CGST (9%) and SGST (9%) processing.
- **PDF Export**: Generates printable professional invoices in PDF format.
- **Persistent Storage**: SQLite database for secure data management.

### 📁 Structure
- `main.py`: API routes and core logic.
- `models.py`: Database table structure.
- `schemas.py`: Data validation and response formatting.
- `database.py`: SQLite connection setup.
- `pdf_gen.py`: Logic for creating PDF invoices.

### ⚙️ Setup
1. Clone the repository.
2. Install dependencies: `pip install fastapi uvicorn sqlalchemy fpdf`.
3. Run the app: `python -m uvicorn main:app --reload`.
4. Access docs: `http://127.0.0.1:8000/docs`.