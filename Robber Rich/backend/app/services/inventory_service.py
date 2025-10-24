from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.inventory import InventoryItem, Warehouse, StockMovement
from app.schemas.inventory import WarehouseCreate, StockMovementCreate

class InventoryService:
    def __init__(self, db: Session):
        self.db = db
    
    # Warehouses
    def get_warehouses(self, skip: int = 0, limit: int = 100) -> List[Warehouse]:
        """Get all warehouses"""
        return self.db.query(Warehouse).offset(skip).limit(limit).all()
    
    def get_warehouse_by_id(self, warehouse_id: str) -> Optional[Warehouse]:
        """Get warehouse by ID"""
        return self.db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    
    def create_warehouse(self, warehouse_data: WarehouseCreate) -> Warehouse:
        """Create new warehouse"""
        db_warehouse = Warehouse(**warehouse_data.dict())
        self.db.add(db_warehouse)
        self.db.commit()
        self.db.refresh(db_warehouse)
        return db_warehouse
    
    def update_warehouse(self, warehouse_id: str, warehouse_data: WarehouseCreate) -> Warehouse:
        """Update warehouse"""
        warehouse = self.get_warehouse_by_id(warehouse_id)
        if not warehouse:
            raise HTTPException(status_code=404, detail="Warehouse not found")
        
        for field, value in warehouse_data.dict().items():
            setattr(warehouse, field, value)
        
        self.db.commit()
        self.db.refresh(warehouse)
        return warehouse
    
    def delete_warehouse(self, warehouse_id: str) -> bool:
        """Delete warehouse"""
        warehouse = self.get_warehouse_by_id(warehouse_id)
        if not warehouse:
            raise HTTPException(status_code=404, detail="Warehouse not found")
        
        self.db.delete(warehouse)
        self.db.commit()
        return True
    
    # Inventory Items
    def get_inventory_items(self, skip: int = 0, limit: int = 100, warehouse_id: Optional[str] = None) -> List[InventoryItem]:
        """Get all inventory items with optional warehouse filter"""
        query = self.db.query(InventoryItem)
        if warehouse_id:
            query = query.filter(InventoryItem.warehouse_id == warehouse_id)
        return query.offset(skip).limit(limit).all()
    
    def get_inventory_item_by_id(self, item_id: str) -> Optional[InventoryItem]:
        """Get inventory item by ID"""
        return self.db.query(InventoryItem).filter(InventoryItem.id == item_id).first()
    
    def get_inventory_by_product(self, product_id: str, warehouse_id: Optional[str] = None) -> List[InventoryItem]:
        """Get inventory items for a specific product"""
        query = self.db.query(InventoryItem).filter(InventoryItem.product_id == product_id)
        if warehouse_id:
            query = query.filter(InventoryItem.warehouse_id == warehouse_id)
        return query.all()
    
    def update_stock_level(self, product_id: str, warehouse_id: str, quantity_change: int, movement_type: str) -> InventoryItem:
        """Update stock level for a product in a warehouse"""
        # Find or create inventory item
        inventory_item = self.db.query(InventoryItem).filter(
            InventoryItem.product_id == product_id,
            InventoryItem.warehouse_id == warehouse_id
        ).first()
        
        if not inventory_item:
            inventory_item = InventoryItem(
                product_id=product_id,
                warehouse_id=warehouse_id,
                quantity_on_hand=0
            )
            self.db.add(inventory_item)
        
        # Update quantity
        if movement_type == "in":
            inventory_item.quantity_on_hand += quantity_change
        elif movement_type == "out":
            inventory_item.quantity_on_hand -= quantity_change
        
        if inventory_item.quantity_on_hand < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient stock"
            )
        
        self.db.commit()
        self.db.refresh(inventory_item)
        return inventory_item
    
    # Stock Movements
    def create_stock_movement(self, movement_data: StockMovementCreate) -> StockMovement:
        """Create stock movement record"""
        db_movement = StockMovement(**movement_data.dict())
        self.db.add(db_movement)
        
        # Update inventory levels
        self.update_stock_level(
            movement_data.product_id,
            movement_data.warehouse_id,
            movement_data.quantity,
            movement_data.movement_type
        )
        
        self.db.commit()
        self.db.refresh(db_movement)
        return db_movement
    
    def get_stock_movements(self, skip: int = 0, limit: int = 100, product_id: Optional[str] = None) -> List[StockMovement]:
        """Get stock movements with optional product filter"""
        query = self.db.query(StockMovement)
        if product_id:
            query = query.filter(StockMovement.product_id == product_id)
        return query.offset(skip).limit(limit).all()



