import asyncio
from typing import Dict, List

async def send_invoice_email(customer_email: str, purchase_data: Dict, items: List[Dict]):
    """
    Simulate sending invoice email to customer (async)
    """
   
    await asyncio.sleep(1)
    
    print(f"\n{'='*50}")
    print(f"EMAIL SENT TO: {customer_email}")
    print(f"{'='*50}")
    print(f"Purchase ID: {purchase_data.get('purchase_id', 'N/A')}")
    print(f"Date: {purchase_data.get('created_at', 'N/A')}")
    print(f"\nITEMS PURCHASED:")
    print(f"{'-'*30}")
    
    for item in items:
        print(f"Product: {item['product_id']}")
        print(f"Quantity: {item['quantity']}")
        print(f"Unit Price: ${item['unit_price']:.2f}")
        print(f"Total: ${item['total_price']:.2f}")
        print(f"{'-'*30}")
    
    print(f"\nSUMMARY:")
    print(f"Total without tax: ${purchase_data.get('total_without_tax', 0):.2f}")
    print(f"Total tax: ${purchase_data.get('total_tax', 0):.2f}")
    print(f"Net price: ${purchase_data.get('net_price', 0):.2f}")
    print(f"Rounded price: ${purchase_data.get('rounded_price', 0):.2f}")
    print(f"Cash paid: ${purchase_data.get('cash_paid', 0):.2f}")
    print(f"Balance: ${purchase_data.get('balance', 0):.2f}")
    print(f"{'='*50}\n")
    
    return True