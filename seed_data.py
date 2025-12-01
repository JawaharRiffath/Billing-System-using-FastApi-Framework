from app.database import SessionLocal, engine
from app import models
from sqlalchemy.orm import Session

def seed_initial_data():
    # Create all tables
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Sample products
        products = [
            {
                "name": "Laptop",
                "product_id": "PROD001",
                "available_stocks": 50,
                "unit_price": 999.99,
                "tax_percentage": 18.0
            },
            {
                "name": "Mouse",
                "product_id": "PROD002", 
                "available_stocks": 100,
                "unit_price": 25.50,
                "tax_percentage": 12.0
            },
            {
                "name": "Keyboard",
                "product_id": "PROD003",
                "available_stocks": 75,
                "unit_price": 45.75,
                "tax_percentage": 12.0
            },
            {
                "name": "Monitor",
                "product_id": "PROD004",
                "available_stocks": 30,
                "unit_price": 299.99,
                "tax_percentage": 18.0
            },
            {
                "name": "USB Cable",
                "product_id": "PROD005",
                "available_stocks": 200,
                "unit_price": 8.99,
                "tax_percentage": 5.0
            }
        ]
        
        for product_data in products:
       
            existing = db.query(models.Product).filter(
                models.Product.product_id == product_data["product_id"]
            ).first()
            
            if not existing:
                db_product = models.Product(**product_data)
                db.add(db_product)
                print(f"Added product: {product_data['name']} ({product_data['product_id']})")
            else:
                print(f"Product already exists: {product_data['name']}")
        
        db.commit()
        print("\nSeed data created successfully!")
        print("Products available:")
        all_products = db.query(models.Product).all()
        for product in all_products:
            print(f"  - {product.product_id}: {product.name} (${product.unit_price:.2f})")
            
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_initial_data()