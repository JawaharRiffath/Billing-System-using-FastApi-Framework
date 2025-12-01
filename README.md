-> Billing System:
A FastAPI-based billing system with automatic tax calculations, denomination-based balance management, and email invoice generation.

-> Features:
  Product Management - CRUD operations for products with stock, price, and tax percentage

  Dynamic Billing - Add multiple products dynamically to a bill

  Tax Calculations - Automatic tax calculation per item

  Balance Denomination - Smart calculation of balance in available denominations

  Email Invoices - Asynchronous email sending (simulated for development)

  Purchase History - View customer purchase history

  RESTful API - Full API endpoints for products and purchases

-> Tech Stack:
 Backend: FastAPI (Python)

 Database: SQLite (with SQLAlchemy ORM)

 Templates: Jinja2

 Async Tasks: Background email processing

 Validation: Pydantic schemas

-> Prerequisites:
   Python 3.8 
   pip (Python package manager)  

  INSTALLATION:           
  1.Clone the repo: 
     git clone <repository-url>
     cd billing_system   
  2.Create Virtual Environment:
     python -m venv venv
     venv\Scripts\activate
  3.Install Dependencies:
      pip install -r requirements.txt
  4.Initialize database:   
     python seed_data.py  #it simply create database & tables,for sample data.           
  5.Run the application:
     uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

 ACCES THE APPLICATION:
   
Main Application: http://localhost:8000

API Documentation: http://localhost:8000/docs

Alternative Docs: http://localhost:8000/redoc                                                        

------------------------------------------------------Usage Guide---------------------------------------------------------------
Step 1: Access Billing Page
Navigate to http://localhost:8000 to access the billing system.

Step 2: Enter Customer Details
Enter customer email address

Add products using "Add Product" button

Available product IDs: PROD001, PROD002, PROD003, PROD004, PROD005

Step 3: Set Denominations
Specify available cash denominations in the shop

Default values are pre-filled

Step 4: Generate Bill
Enter cash paid by customer

Click "Generate Bill"

Step 5: View Results
Bill summary with tax calculations

Balance amount

Denomination breakdown for balance

Email notification sent (simulated in console)

Sample Test Data
Email: test@example.com

Products: PROD001 (Qty: 2), PROD002 (Qty: 1)

Cash Paid: 2500

Expected Balance: ₹112.00

----------------------------------------------API Endpoints--------------------------------------------------------------------
Products API
GET /api/products/ - List all products

POST /api/products/ - Create new product

Web Pages
GET / - Billing page 1 (Input form)

POST /generate-bill - Generate bill and show summary

GET /purchase-history/{email} - View purchase history

GET /purchase-details/{purchase_id} - View purchase details

Database Schema
Products Table
id - Primary key

name - Product name

product_id - Unique product identifier

available_stocks - Available quantity

unit_price - Price per unit

tax_percentage - Tax percentage

Customers Table
id - Primary key

email - Customer email (unique)

Purchases Table
id - Primary key

purchase_id - Unique purchase identifier

customer_email - Customer email

total_without_tax - Total before tax

total_tax - Total tax amount

net_price - Final price

cash_paid - Amount paid by customer

balance - Balance amount

created_at - Purchase timestamp

Key Features Explained:
1. Tax Calculation
Each product has its own tax percentage

Tax calculated per item: price × quantity × (tax_percentage/100)

Total tax = Sum of all item taxes

2. Balance Denomination
Algorithm calculates optimal denomination breakdown

Uses available denominations in shop

Returns minimum number of notes/coins

3. Email Service
Simulated email sending for development

In production, configure SMTP settings in email_service.py

Runs asynchronously in background

4. Dynamic Product Addition
Add unlimited products using "Add Product" button

JavaScript dynamically adds input fields

Each product validated separately

Steps for Production:
Configure real database (PostgreSQL recommended)

Set up real email service (update email_service.py)

Configure environment variables

Use production server (uvicorn with workers)

Set up HTTPS/SSL

Configure logging
