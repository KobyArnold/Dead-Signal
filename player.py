# Dead Signal - Player Class
# This file manages the player's resources, inventory,
# location, and mission progress.

from item import Item
from display import display_status
from math import isfinite


class Player:
    """Store the specialist's resources and mission progress."""

    RESOURCE_LIMITS = {
        "health": 100,
        "security": 100,
        "time": 60,
        "integrity": 100
    }

    def __init__(self, name: str) -> None:
        """Initialize the player and their starting resources."""

        self.name = name or "Unknown Specialist"

        self.health = 100
        self.security = 10
        self.time = self.RESOURCE_LIMITS["time"]
        self.integrity = 75.5

        self.current_location = "Main Hallway"

        self.inventory: list[Item] = []

        self.terminal_restored = False
        self.network_restored = False
        self.escaped = False

    def change_resource(self, resource: str, amount: float) -> float:
        """Increase or decrease a player's resource."""

        # Make sure the resource exists before changing it.
        if resource not in self.RESOURCE_LIMITS:
            raise ValueError("Invalid player resource.")

        # Prevent invalid numerical values.
        if not isfinite(amount):
            raise ValueError("Resource change must be finite.")

        current_value = getattr(self, resource)

        # Time has a different maximum from the other resources.
        maximum = self.RESOURCE_LIMITS[resource]

        # Prevent resources from going outside their boundaries.
        new_value = max(0, min(maximum, current_value + amount))

        setattr(self, resource, new_value)

        return new_value

    def take_damage(self, damage: int) -> None:
        """Reduce the player's health."""

        # Prevent negative damage from restoring health.
        if damage < 0:
            raise ValueError("Damage cannot be negative.")

        self.change_resource("health", -damage)

    def restore_health(self, amount: int) -> None:
        """Restore the player's health."""

        # Prevent negative healing from damaging the player.
        if amount < 0:
            raise ValueError("Healing cannot be negative.")

        self.change_resource("health", amount)

    def has_item(self, item_name: str) -> bool:
        """Check whether an item exists in the inventory."""

        for item in self.inventory:

            if item.name == item_name:
                return True

        return False

    def add_item(self, item: Item) -> bool:
        """Add an item to the player's inventory."""

        # Prevent duplicate items from being collected.
        if self.has_item(item.name):
            return False

        self.inventory.append(item)

        return True

    def use_medkit(self) -> bool:
        """Use a medical kit to restore health."""

        # Do not waste a medical kit at full health.
        if self.health >= 100:
            return False

        for item in self.inventory:

            if item.name == "Medical Kit":

                self.restore_health(item.value)

                self.inventory.remove(item)

                return True

        return False

    def move_to(self, location_name: str) -> None:
        """Update the player's current location."""

        self.current_location = location_name

    def show_status(self) -> None:
        """Display the player's status using the Rich library."""

        # The display module handles all visual formatting.
        display_status(self)

    def mission_result(self) -> str:
        """Determine whether the player has won or lost."""

        if self.time <= 0:
            return "LOSE: Permanent lockdown activated."

        if self.health <= 0:
            return "LOSE: Your health reached zero."

        if self.security >= 100:
            return "LOSE: Automated security captured you."

        if self.escaped:
            return "WIN: You restored the network and escaped!"

        return "ONGOING"