from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.product import Product, ProductCategory, ProductVariant
from app.schemas.product import ProductCreate, ProductUpdate, ProductCategoryCreate

class ProductService:
    def __init__(self, db: Session):
        self.db = db
    
    # Product Categories
    def get_categories(self, skip: int = 0, limit: int = 100) -> List[ProductCategory]:
        """Get all product categories"""
        return self.db.query(ProductCategory).offset(skip).limit(limit).all()
    
    def get_category_by_id(self, category_id: str) -> Optional[ProductCategory]:
        """Get category by ID"""
        return self.db.query(ProductCategory).filter(ProductCategory.id == category_id).first()
    
    def create_category(self, category_data: ProductCategoryCreate) -> ProductCategory:
        """Create new product category"""
        db_category = ProductCategory(**category_data.dict())
        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category
    
    def update_category(self, category_id: str, category_data: ProductCategoryCreate) -> ProductCategory:
        """Update product category"""
        category = self.get_category_by_id(category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        
        for field, value in category_data.dict().items():
            setattr(category, field, value)
        
        self.db.commit()
        self.db.refresh(category)
        return category
    
    def delete_category(self, category_id: str) -> bool:
        """Delete product category"""
        category = self.get_category_by_id(category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        
        self.db.delete(category)
        self.db.commit()
        return True
    
    # Products
    def get_products(self, skip: int = 0, limit: int = 100, category_id: Optional[str] = None) -> List[Product]:
        """Get all products with optional category filter"""
        query = self.db.query(Product)
        if category_id:
            query = query.filter(Product.category_id == category_id)
        return query.offset(skip).limit(limit).all()
    
    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """Get product by ID"""
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def get_product_by_sku(self, sku: str) -> Optional[Product]:
        """Get product by SKU"""
        return self.db.query(Product).filter(Product.sku == sku).first()
    
    def create_product(self, product_data: ProductCreate) -> Product:
        """Create new product"""
        # Check if SKU already exists
        existing_product = self.get_product_by_sku(product_data.sku)
        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product with this SKU already exists"
            )
        
        db_product = Product(**product_data.dict())
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product
    
    def update_product(self, product_id: str, product_data: ProductUpdate) -> Product:
        """Update product"""
        product = self.get_product_by_id(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        
        # Check SKU uniqueness if being updated
        if product_data.sku and product_data.sku != product.sku:
            existing_product = self.get_product_by_sku(product_data.sku)
            if existing_product:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Product with this SKU already exists"
                )
        
        for field, value in product_data.dict(exclude_unset=True).items():
            setattr(product, field, value)
        
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def delete_product(self, product_id: str) -> bool:
        """Delete product"""
        product = self.get_product_by_id(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        
        self.db.delete(product)
        self.db.commit()
        return True
    
    # Product Variants
    def get_product_variants(self, product_id: str) -> List[ProductVariant]:
        """Get all variants for a product"""
        return self.db.query(ProductVariant).filter(ProductVariant.product_id == product_id).all()
    
    def create_product_variant(self, product_id: str, variant_data: dict) -> ProductVariant:
        """Create new product variant"""
        variant_data['product_id'] = product_id
        db_variant = ProductVariant(**variant_data)
        self.db.add(db_variant)
        self.db.commit()
        self.db.refresh(db_variant)
        return db_variant



