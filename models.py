from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from db import Base
from datetime import datetime

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    email = Column(String(255), unique=True)
    password = Column(String(255))


class Reports(Base):
    __tablename__ = 'reports'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    resume_text = Column(Text)
    result = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)