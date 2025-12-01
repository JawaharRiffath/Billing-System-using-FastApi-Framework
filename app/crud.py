from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional

def get_product_by_id(db: Session, product_id: str):
    return db.query(models.Product).filter(models.Product.product_id == product_id).first()

def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_customer_by_email(db: Session, email: str):
    return db.query(models.Customer).filter(models.Customer.email == email).first()

def create_customer(db: Session, email: str):
    db_customer = models.Customer(email=email)
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def create_purchase(db: Session, purchase: schemas.PurchaseCreate, customer_id: int):
    db_purchase = models.Purchase(
        customer_email=purchase.customer_email,
        customer_id=customer_id,
        total_without_tax=0.0,
        total_tax=0.0,
        net_price=0.0,
        rounded_price=0.0,
        cash_paid=purchase.cash_paid,
        balance=0.0
    )
    db.add(db_purchase)
    db.commit()
    db.refresh(db_purchase)
    return db_purchase

def get_purchases_by_email(db: Session, email: str):
    return db.query(models.Purchase).filter(models.Purchase.customer_email == email).all()

def get_purchase_by_id(db: Session, purchase_id: int):
    return db.query(models.Purchase).filter(models.Purchase.id == purchase_id).first()