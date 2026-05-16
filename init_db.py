from db import engine, Base
from models import User, Reports

# Create all tables in the database
Base.metadata.create_all(engine)
print("Database tables created successfully!")
