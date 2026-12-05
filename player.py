# Dead Signal - MS539 Core Developer Track
# This file manages the player's resources, inventory,
# location, and mission progress.

from item import Item


class Player:
    """Represent the player and manage their resources and inventory."""

    def __init__(self, name: str) -> None:
        """Create the player with their starting information."""

        self.name = name or "Unknown Specialist"
        self.health = 100
        self.security = 10
        self.time = 60
        self.integrity = 75.5
        self.current_location = "Main Hallway"

        # Store Item objects inside the player's inventory.
        self.inventory: list[Item] = []

        self.terminal_restored = False
        self.network_restored = False
        self.escaped = False

    def change_resource(self, resource: str, amount: float) -> float:
        """Update a resource and keep it between zero and 100."""

        # Verify that the resource is valid.
        if resource not in ("health", "security", "time", "integrity"):
            raise ValueError("Invalid player resource.")

        current_value = getattr(self, resource)

        # Prevent resources from exceeding their allowed limits.
        new_value = max(0, min(100, current_value + amount))

        setattr(self, resource, new_value)

        return new_value

    def take_damage(self, damage: int) -> None:
        """Decrease the player's health using a valid damage amount."""

        # BUG FIX: Negative damage previously restored health.
        # Reject negative damage before changing player health.
        if damage < 0:
            raise ValueError("Damage cannot be negative.")

        self.change_resource("health", -damage)

    def restore_health(self, amount: int) -> None:
        """Restore health without exceeding 100."""

        # BUG FIX: Negative healing previously reduced health.
        # Reject negative healing before changing player health.
        if amount < 0:
            raise ValueError("Healing cannot be negative.")

        self.change_resource("health", amount)

    def has_item(self, item_name: str) -> bool:
        """Check whether an item is in the inventory."""

        for item in self.inventory:

            if item.name == item_name:
                return True

        return False

    def add_item(self, item: Item) -> bool:
        """Add an item unless it is already owned."""

        # Prevent the player from collecting duplicate items.
        if self.has_item(item.name):
            return False

        self.inventory.append(item)

        return True

    def use_medkit(self) -> bool:
        """Restore health using a medical kit and consume it."""

        # Do not waste a medical kit if health is already full.
        if self.health >= 100:
            return False

        for item in self.inventory:

            if item.name == "Medical Kit":

                self.restore_health(item.value)

                # Remove the medical kit after it has been used.
                self.inventory.remove(item)

                return True

        return False

    def move_to(self, location_name: str) -> None:
        """Update the player's current location."""

        self.current_location = location_name

    def show_status(self) -> None:
        """Display resources, inventory, and mission progress."""

        print("\n========== PLAYER STATUS ==========")

        print(f"Specialist: {self.name}")
        print(f"Location: {self.current_location}")
        print(f"Health: {self.health}/100")
        print(f"Security Alert: {self.security}/100")
        print(f"Time Remaining: {self.time} minutes")
        print(f"System Integrity: {self.integrity:.1f}%")

        # Display the names of all items in the inventory.
        item_names = [item.name for item in self.inventory]

        print("Inventory:", ", ".join(item_names) or "Empty")
        print("Terminal Restored:", self.terminal_restored)
        print("Network Restored:", self.network_restored)

    def mission_result(self) -> str:
        """Determine whether the player won, lost, or is still playing."""

        # Check each condition that causes the player to lose.
        if self.time <= 0:
            return "LOSE: Permanent lockdown activated."

        if self.health <= 0:
            return "LOSE: Your health reached zero."

        if self.security >= 100:
            return "LOSE: Automated security captured you."

        # Check whether the player successfully escaped.
        if self.escaped:
            return "WIN: You restored the network and escaped!"

        return "ONGOING"