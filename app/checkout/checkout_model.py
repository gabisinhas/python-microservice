from enum import Enum
from sqlalchemy import Column, DateTime, Float, Integer, String
from datetime import timezone
from datetime import datetime
from app.infra.database import Base

class CheckoutStatus(Enum):
    """Enum represents the different state of checkout process"""
    
    PENDING="pending"
    SUCCESS="success"
    PROCESSING_PAYMENT="processing_payment"
    PROCESSING_INVENTORY="processing_inventory"
    CREATING_ORDER="creating_order"
    FAILED="failed"
    
class Checkout(Base):
    __tablename__="checkouts"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_email = Column(String(128), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.now(timezone.utc))
    payment_id = Column(String(64), nullable=True)
    order_id = Column(String(64), nullable=True)
    status = Column(String(24), default=CheckoutStatus.PENDING.value, nullable=False)
    error = Column(String, nullable=True)
    total_amount = Column(Float, nullable=False)