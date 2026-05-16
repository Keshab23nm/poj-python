from db import engine, Base
from models import User, Reports

# Drop existing tables
Base.metadata.drop_all(engine)

# Create all tables with updated schema
Base.metadata.create_all(engine)
print("Database schema updated successfully!")
