from fastapi import FastAPI, Request, Depends, HTTPException, BackgroundTasks, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List, Optional
import os
import uuid
from datetime import datetime

from . import models, schemas, crud
from .database import SessionLocal, engine, get_db
from .denomination_calc import calculate_denominations
from .email_service import send_invoice_email


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Billing System", version="1.0.0")


templates = Jinja2Templates(directory="templates")

os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Default denominations in shop
DEFAULT_DENOMINATIONS = {500: 10, 50: 20, 20: 30, 10: 40, 5: 50, 2: 100, 1: 200}

@app.get("/", response_class=HTMLResponse)
async def billing_page1(request: Request, db: Session = Depends(get_db)):
    products = crud.get_products(db)
    return templates.TemplateResponse("billing_page1.html", {
        "request": request, 
        "products": products,
        "denominations": DEFAULT_DENOMINATIONS
    })

@app.post("/generate-bill")
async def generate_bill(
    request: Request, 
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    form_data = await request.form()
    
    customer_email = form_data.get("customer_email")
    cash_paid = float(form_data.get("cash_paid", 0))
    
   
    products = []
    i = 0
    while f"products[{i}][product_id]" in form_data:
        product_id = form_data.get(f"products[{i}][product_id]")
        quantity = int(form_data.get(f"products[{i}][quantity]", 0))
        if product_id and quantity > 0:
            products.append({
                "product_id": product_id,
                "quantity": quantity
            })
        i += 1
    
  
    denominations = {}
    for denom in [500, 50, 20, 10, 5, 2, 1]:
        count = int(form_data.get(f"denominations[{denom}]", 0))
        if count > 0:
            denominations[denom] = count
    

    total_without_tax = 0
    total_tax = 0
    purchase_items = []
    
    for product_data in products:
        product = crud.get_product_by_id(db, product_data["product_id"])
        if product:
            quantity = product_data["quantity"]
            purchase_price = product.unit_price * quantity
            tax_payable = purchase_price * (product.tax_percentage / 100)
            total_price = purchase_price + tax_payable
            
            total_without_tax += purchase_price
            total_tax += tax_payable
            
            purchase_items.append({
                "product_id": product.product_id,
                "quantity": quantity,
                "unit_price": product.unit_price,
                "purchase_price": purchase_price,
                "tax_percentage": product.tax_percentage,
                "tax_payable": tax_payable,
                "total_price": total_price
            })
        else:
            # If product not found, use default values
            quantity = product_data["quantity"]
            unit_price = 10.0  # default price
            tax_percentage = 10.0  # default tax
            purchase_price = unit_price * quantity
            tax_payable = purchase_price * (tax_percentage / 100)
            total_price = purchase_price + tax_payable
            
            total_without_tax += purchase_price
            total_tax += tax_payable
            
            purchase_items.append({
                "product_id": product_data["product_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "purchase_price": purchase_price,
                "tax_percentage": tax_percentage,
                "tax_payable": tax_payable,
                "total_price": total_price
            })
    
    net_price = total_without_tax + total_tax
    rounded_price = int(net_price)  
    balance = cash_paid - rounded_price
    
    if balance < 0:
        balance = 0
    
    balance_denominations = calculate_denominations(balance, denominations)
   #this is for displaying the purchase data
    purchase_data = {
        "purchase_id": str(uuid.uuid4())[:8],
        "customer_email": customer_email,
        "total_without_tax": round(total_without_tax, 2),
        "total_tax": round(total_tax, 2),
        "net_price": round(net_price, 2),
        "rounded_price": rounded_price,
        "cash_paid": cash_paid,
        "balance": round(balance, 2),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Send email in background (simulated for now)
    background_tasks.add_task(send_invoice_email, customer_email, purchase_data, purchase_items)
    
    return templates.TemplateResponse("billing_page2.html", {
        "request": request,
        "purchase_data": purchase_data,
        "purchase_items": purchase_items,
        "balance_denominations": balance_denominations
    })

@app.get("/purchase-history/{email}", response_class=HTMLResponse)
async def purchase_history(request: Request, email: str, db: Session = Depends(get_db)):
    
    purchases = []
    return templates.TemplateResponse("purchase_history.html", {
        "request": request,
        "email": email,
        "purchases": purchases
    })

@app.get("/purchase-details/{purchase_id}", response_class=HTMLResponse)
async def purchase_details(request: Request, purchase_id: int, db: Session = Depends(get_db)):

    return templates.TemplateResponse("purchase_details.html", {
        "request": request,
        "purchase": None
    })


@app.get("/api/products/", response_model=List[schemas.Product])
async def get_products_api(db: Session = Depends(get_db)):
    return crud.get_products(db)

@app.post("/api/products/", response_model=schemas.Product)
async def create_product_api(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)