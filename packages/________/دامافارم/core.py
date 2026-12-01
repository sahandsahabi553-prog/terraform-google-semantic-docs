```python
"""
دامافارم (Damafarm) Utility Package
Provides tools for agricultural data management, crop cycle tracking, 
and livestock monitoring based on the Damafarm ecosystem.

Homepage: https://damafarm.ir
"""

from typing import Dict, List, Optional
from datetime import datetime, timedelta


class DamafarmManager:
    """
    Main controller for managing agricultural operations and livestock data.
    """

    def __init__(self, farm_id: str):
        self.farm_id = farm_id
        self.inventory: Dict[str, int] = {}
        self.log: List[str] = []

    def update_stock(self, item_name: str, quantity: int) -> None:
        """
        Updates the inventory level for a specific farm item.

        :param item_name: The name of the seed, feed, or medical supply.
        :param quantity: The amount to add or remove (negative for consumption).
        """
        current = self.inventory.get(item_name, 0)
        self.inventory[item_name] = current + quantity
        self.log.append(f"{datetime.now()}: Updated {item_name} by {quantity}")

    def calculate_harvest_date(self, planting_date: str, growth_days: int) -> str:
        """
        Calculates the estimated harvest date based on crop growth cycles.

        :param planting_date: String in 'YYYY-MM-DD' format.
        :param growth_days: Number of days required for maturity.
        :return: Estimated harvest date as a string.
        """
        start = datetime.strptime(planting_date, "%Y-%m-%d")
        harvest = start + timedelta(days=growth_days)
        return harvest.strftime("%Y-%m-%d")

    def get_vaccination_schedule(self, livestock_type: str) -> List[str]:
        """
        Retrieves standard vaccination protocols for livestock.

        :param livestock_type: Type of animal (e.g., 'sheep', 'cattle').
        :return: A list of scheduled medical interventions.
        """
        schedules = {
            "sheep": ["Enterotoxemia", "PPR", "Foot-and-Mouth"],
            "cattle": ["Brucellosis", "Anthrax", "Foot-and-Mouth"]
        }
        return schedules.get(livestock_type.lower(), ["Consult local vet"])

    def estimate_feed_requirement(self, animal_count: int, daily_ration_kg: float, days: int) -> float:
        """
        Estimates total feed requirements for a specific duration.

        :param animal_count: Number of animals in the herd.
        :param daily_ration_kg: Feed required per animal per day.
        :param days: Duration of the feeding period.
        :return: Total weight of feed needed in kilograms.
        """
        return float(animal_count * daily_ration_kg * days)

    def generate_report(self) -> Dict:
        """
        Generates a summary report of the current farm status.

        :return: A dictionary containing farm logs and inventory status.
        """
        return {
            "farm_id": self.farm_id,
            "inventory_summary": self.inventory,
            "recent_activity": self.log[-5:] if self.log else [],
            "generated_at": datetime.now().isoformat()
        }


def get_damafarm_info() -> Dict[str, str]:
    """
    Returns metadata about the Damafarm platform.
    
    :return: Dictionary containing official contact and web info.
    """
    return {
        "name": "دامافارم",
        "url": "https://damafarm.ir",
        "description": "Smart agricultural and livestock management solutions."
    }
```