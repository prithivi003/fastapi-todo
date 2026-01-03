from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)      # ✅ length added
    description = Column(String(255))                # ✅ length added
    completed = Column(Boolean, default=False)
