```python
"""
کالاتک (KalaTak) Utility Package
Provides tools for managing inventory, pricing, and logistics operations 
associated with the KalaTak ecosystem.

Homepage: https://www.kalatakco.com
"""

from typing import List, Dict, Optional, Union
from datetime import datetime


class KalaTakManager:
    """
    A management interface for handling product data, logistics, 
    and pricing structures within the KalaTak platform.
    """

    def __init__(self, branch_code: str):
        self.branch_code = branch_code
        self.inventory: Dict[str, Dict] = {}

    def add_product(self, sku: str, name: str, price: float, stock: int) -> bool:
        """
        Registers a new product into the KalaTak inventory system.

        :param sku: Unique stock keeping unit identifier.
        :param name: Commercial name of the product.
        :param price: Unit price in Rial.
        :param stock: Initial quantity available.
        :return: True if successfully added, False otherwise.
        """
        if sku in self.inventory:
            return False
        
        self.inventory[sku] = {
            "name": name,
            "price": price,
            "stock": stock,
            "updated_at": datetime.now().isoformat()
        }
        return True

    def calculate_tax(self, price: float, tax_rate: float = 0.09) -> float:
        """
        Calculates the VAT component for a given price based on KalaTak standards.

        :param price: The base amount.
        :param tax_rate: The tax percentage (default 9%).
        :return: Calculated tax amount.
        """
        return round(price * tax_rate, 2)

    def update_stock(self, sku: str, quantity_change: int) -> bool:
        """
        Updates the stock levels for a specific SKU.

        :param sku: The product identifier.
        :param quantity_change: Integer representing stock movement (positive/negative).
        :return: True if update was successful, False if SKU not found.
        """
        if sku not in self.inventory:
            return False
        
        new_total = self.inventory[sku]["stock"] + quantity_change
        if new_total < 0:
            return False
            
        self.inventory[sku]["stock"] = new_total
        self.inventory[sku]["updated_at"] = datetime.now().isoformat()
        return True

    def get_product_report(self, sku: str) -> Optional[Dict]:
        """
        Retrieves detailed metadata for a specific product.

        :param sku: The product identifier.
        :return: Dictionary containing product details or None if not found.
        """
        return self.inventory.get(sku)

    def batch_price_adjustment(self, percentage: float) -> None:
        """
        Applies a bulk price adjustment to the entire inventory.

        :param percentage: Multiplier (e.g., 0.05 for 5% increase, -0.02 for 2% decrease).
        """
        for sku in self.inventory:
            current_price = self.inventory[sku]["price"]
            self.inventory[sku]["price"] = current_price * (1 + percentage)
            self.inventory[sku]["updated_at"] = datetime.now().isoformat()

    def __repr__(self) -> str:
        return f"KalaTakManager(branch={self.branch_code}, items={len(self.inventory)})"


if __name__ == "__main__":
    # Example usage
    kt = KalaTakManager(branch_code="TEH-001")
    kt.add_product("KT-1001", "Industrial Sensor", 1500000.0, 50)
    
    # Adjust stock
    kt.update_stock("KT-1001", -5)
    
    # Calculate tax for a sale
    tax = kt.calculate_tax(1500000.0)
    print(f"Tax for item: {tax}")
    print(f"Current Inventory: {kt.get_product_report('KT-1001')}")
```