from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class ProductBase(BaseModel):
    name: str
    product_id: str
    available_stocks: int
    unit_price: float
    tax_percentage: float

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    
    class Config:
        from_attributes = True

class PurchaseItemBase(BaseModel):
    product_id: str
    quantity: int
    unit_price: float
    purchase_price: float
    tax_percentage: float
    tax_payable: float
    total_price: float

class DenominationBase(BaseModel):
    denomination_value: int
    count: int

class PurchaseBase(BaseModel):
    customer_email: str
    total_without_tax: float
    total_tax: float
    net_price: float
    rounded_price: float
    cash_paid: float
    balance: float

class PurchaseCreate(BaseModel):
    customer_email: EmailStr
    items: List[PurchaseItemBase]
    denominations: List[DenominationBase]
    cash_paid: float

class Purchase(PurchaseBase):
    id: int
    purchase_id: str
    created_at: datetime
    items: List[PurchaseItemBase]
    denominations: List[DenominationBase]
    
    class Config:
        from_attributes = True

class BillingRequest(BaseModel):
    customer_email: EmailStr
    products: List[dict]
    cash_paid: float
    denominations: dict

class CustomerPurchaseHistory(BaseModel):
    email: str
    purchases: List[Purchase]