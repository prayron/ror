from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from app.core.database import Base
import enum

class Recipe(Base):
    __tablename__ = "recipes"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recipe_name = Column(String(200), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=True)
    
    # Recipe details
    description = Column(Text, nullable=True)
    version = Column(String(20), default="1.0")
    batch_size = Column(Numeric(10, 4), nullable=False, default=1)  # Base batch size
    unit = Column(String(20), nullable=False, default="kg")  # kg, pieces, etc.
    
    # Production details
    preparation_time = Column(Integer, nullable=True)  # minutes
    cooking_time = Column(Integer, nullable=True)  # minutes
    cooling_time = Column(Integer, nullable=True)  # minutes
    total_time = Column(Integer, nullable=True)  # minutes
    
    # Instructions
    instructions = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    
    # Status
    is_active = Column(Boolean, default=True)
    is_approved = Column(Boolean, default=False)
    approved_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    approved_at = Column(DateTime, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Relationships
    product = relationship("Product")
    created_by_user = relationship("User")
    approved_by_user = relationship("User")
    ingredients = relationship("RecipeIngredient", back_populates="recipe", cascade="all, delete-orphan")
    batches = relationship("Batch", back_populates="recipe")
    production_orders = relationship("ProductionOrder", back_populates="recipe")

class RecipeIngredient(Base):
    __tablename__ = "recipe_ingredients"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recipe_id = Column(UUID(as_uuid=True), ForeignKey("recipes.id"), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    
    # Ingredient details
    quantity = Column(Numeric(10, 4), nullable=False)
    unit = Column(String(20), nullable=False)  # kg, g, ml, pieces, etc.
    percentage = Column(Numeric(5, 2), nullable=True)  # Percentage of total recipe
    
    # Cost tracking
    unit_cost = Column(Numeric(10, 4), nullable=True, default=0)
    total_cost = Column(Numeric(10, 2), nullable=True, default=0)
    
    # Additional info
    notes = Column(Text, nullable=True)
    is_optional = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    recipe = relationship("Recipe", back_populates="ingredients")
    product = relationship("Product", back_populates="recipe_ingredients")

