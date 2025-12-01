from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from .database import Base

def generate_uuid():
    return str(uuid.uuid4())

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    product_id = Column(String(50), unique=True, index=True, default=generate_uuid)
    available_stocks = Column(Integer, default=0)
    unit_price = Column(Float, nullable=False)
    tax_percentage = Column(Float, default=0.0)
    
    purchase_items = relationship("PurchaseItem", back_populates="product")

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    
    purchases = relationship("Purchase", back_populates="customer")

class Purchase(Base):
    __tablename__ = "purchases"
    
    id = Column(Integer, primary_key=True, index=True)
    purchase_id = Column(String(50), unique=True, index=True, default=generate_uuid)
    customer_email = Column(String(255), nullable=False)
    total_without_tax = Column(Float, default=0.0)
    total_tax = Column(Float, default=0.0)
    net_price = Column(Float, default=0.0)
    rounded_price = Column(Float, default=0.0)
    cash_paid = Column(Float, default=0.0)
    balance = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    customer_id = Column(Integer, ForeignKey("customers.id"))
    customer = relationship("Customer", back_populates="purchases")
    items = relationship("PurchaseItem", back_populates="purchase")
    denominations = relationship("Denomination", back_populates="purchase")

class PurchaseItem(Base):
    __tablename__ = "purchase_items"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(String(50), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    purchase_price = Column(Float, nullable=False)
    tax_percentage = Column(Float, nullable=False)
    tax_payable = Column(Float, nullable=False)
    total_price = Column(Float, nullable=False)
    
    purchase_id = Column(Integer, ForeignKey("purchases.id"))
    purchase = relationship("Purchase", back_populates="items")
    
    product_rel_id = Column(Integer, ForeignKey("products.id"))
    product = relationship("Product", back_populates="purchase_items")

class Denomination(Base):
    __tablename__ = "denominations"
    
    id = Column(Integer, primary_key=True, index=True)
    denomination_value = Column(Integer, nullable=False)
    count = Column(Integer, nullable=False)
    
    purchase_id = Column(Integer, ForeignKey("purchases.id"))
    purchase = relationship("Purchase", back_populates="denominations")