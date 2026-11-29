
# Dead Signal - MS539 Core Developer Track
# This file manages the player's information and actions.

from item import Item


class Player:
    """Represent the player and manage their resources and inventory."""

    def __init__(self, name: str) -> None:
        """Create the player with their starting information."""

        # Give the player a default name if nothing is entered.
        self.name = name or "Unknown Specialist"

        # Set the player's starting resources.
        self.health = 100
        self.security = 10
        self.time = 60
        self.integrity = 75.5

        # Store the player's current location.
        self.current_location = "Main Hallway"

        # Create an inventory that stores Item objects.
        self.inventory: list[Item] = []

        # Track the player's mission progress.
        self.terminal_restored = False
        self.network_restored = False
        self.escaped = False

    def change_resource(self, resource: str, amount: float) -> float:
        """Update a resource without allowing it below 0 or above 100."""

        # List the resources that can be changed.
        valid_resources = ("health", "security", "time", "integrity")

        # Make sure the resource exists.
        if resource not in valid_resources:

            raise ValueError("Invalid player resource.")

        # Get the current value of the resource.
        current_value = getattr(self, resource)

        # Calculate the new value.
        new_value = max(0, min(100, current_value + amount))

        # Update the resource inside the Player object.
        setattr(self, resource, new_value)

        return new_value

    def take_damage(self, damage: int) -> None:
        """Decrease the player's health."""

        self.change_resource("health", -damage)

    def restore_health(self, amount: int) -> None:
        """Restore the player's health without exceeding 100."""

        self.change_resource("health", amount)

    def has_item(self, item_name: str) -> bool:
        """Check whether the player has a specific item."""

        # Look through the objects in the inventory.
        for item in self.inventory:

            if item.name == item_name:

                return True

        return False

    def add_item(self, item: Item) -> bool:
        """Add an Item object if the player does not already have it."""

        # Prevent duplicate items from being collected.
        if self.has_item(item.name):

            return False

        # Add the object to the inventory.
        self.inventory.append(item)

        return True

    def use_medkit(self) -> bool:
        """Use a medical kit to restore the player's health."""

        # Do not use a medical kit if health is already full.
        if self.health >= 100:

            return False

        # Search the inventory for a medical kit.
        for item in self.inventory:

            if item.name == "Medical Kit":

                # Restore health using the item's value.
                self.restore_health(item.value)

                # Remove the medical kit after using it.
                self.inventory.remove(item)

                return True

        return False

    def move_to(self, location_name: str) -> None:
        """Update the player's current location."""

        self.current_location = location_name

    def show_status(self) -> None:
        """Display the player's information and mission progress."""

        print("\n========== PLAYER STATUS ==========")

        print(f"Specialist: {self.name}")
        print(f"Location: {self.current_location}")
        print(f"Health: {self.health}/100")
        print(f"Security Alert: {self.security}/100")
        print(f"Time Remaining: {self.time} minutes")
        print(f"System Integrity: {self.integrity:.1f}%")

        # Display the names of the objects in the inventory.
        if self.inventory:

            item_names = []

            for item in self.inventory:

                item_names.append(item.name)

            print("Inventory:", ", ".join(item_names))

        else:

            print("Inventory: Empty")

        print("Terminal Restored:", self.terminal_restored)
        print("Network Restored:", self.network_restored)

    def mission_result(self) -> str:
        """Determine whether the player has won, lost, or is still playing."""

        # Check if the player has run out of time.
        if self.time <= 0:

            return "LOSE: Permanent lockdown activated."

        # Check if the player has lost all their health.
        if self.health <= 0:

            return "LOSE: Your health reached zero."

        # Check if the security alert has reached its maximum.
        if self.security >= 100:

            return "LOSE: Automated security captured you."

        # Check if the player successfully escaped.
        if self.escaped:

            return "WIN: You restored the network and escaped!"

        return "ONGOING"
