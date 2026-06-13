from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base=declarative_base()

class Product(Base):
    """Inventory table"""
    __tablename__ = 'products'

    id=Column(Integer, primary_key=True, autoincrement=True)
    name=Column(String(100), nullable=False, unique=True)
    stock_quantity=Column(Integer, default=0)        # მიმდინარე მარაგი
    critical_threshold= Column(Integer, default=10)   # კრიტიკული ზღვარი შეტყობინებისთვის
    price =Column(Float, nullable=False)
    
    # კავშირი შეკვეთებთან
    orders=relationship("Order", back_populates="product")

class Order(Base):
    """ Orders table"""
    __tablename__='orders'

    id =Column(Integer, primary_key=True, autoincrement=True)
    customer_name =Column(String(100), nullable=False)
    customer_email =Column(String(100), nullable=False)
    product_id =Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity =Column(Integer, default=1)
    total_price= Column(Float, nullable=False)
    status =Column(String(50), default="New") # New -> Processing -> Shipping -> Delivered
    sentiment =Column(String(50), default="Neutral") # Neutral, Positive, Angry (CRM-ისთვის)
    created_at= Column(DateTime, default=datetime.utcnow)

    product = relationship("Product", back_populates="orders")

class Workflow(Base):
    """AI Workflows table"""
    __tablename__='workflows'

    id =Column(Integer, primary_key=True, autoincrement=True)
    name =Column(String(150), nullable=False)
    description= Column(Text, nullable=True) # მომხმარებლის მიერ ჩაწერილი ტექსტი
    structure_json = Column(Text, nullable=False) # AI-ს მიერ დაბრუნებული ბლოკების სქემა (JSON სტრინგი)
    is_active = Column(Integer, default=1) # 1 = აქტიური, 0 = გათიშული
    created_at= Column(DateTime, default=datetime.utcnow)