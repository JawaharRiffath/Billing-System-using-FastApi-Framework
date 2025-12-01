# Simple test to check if everything works
from app.database import engine
from app import models


print("Creating database tables...")
models.Base.metadata.create_all(bind=engine)
print("Tables created successfully!")

print("\nYou can now run: uvicorn app.main:app --reload --port 8000")