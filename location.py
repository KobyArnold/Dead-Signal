
# Dead Signal - MS539 Core Developer Track
# This file represents the different locations in the game.

from item import Item
from hazard import Hazard


class Location:
    """Represent an area that the player can explore."""

    def __init__(self, name: str, description: str) -> None:
        """Create a location with its starting information."""

        self.name = name
        self.description = description

        # Store the available exits.
        self.exits: dict[str, str] = {}

        # Store Item objects available at this location.
        self.items: dict[str, Item] = {}

        # Store Hazard objects that can occur at this location.
        self.hazards: list[Hazard] = []

        # Track whether the player has visited the location.
        self.visited = False

    def add_exit(self, choice: str, destination: str) -> None:
        """Add an available exit to the location."""

        self.exits[choice] = destination

    def add_item(self, locker: str, item: Item) -> None:
        """Place an Item object inside a locker."""

        self.items[locker] = item

    def remove_item(self, locker: str) -> Item:
        """Remove and return an item from a locker."""

        return self.items.pop(locker)

    def add_hazard(self, hazard: Hazard) -> None:
        """Add a Hazard object to the location."""

        self.hazards.append(hazard)

    def enter(self) -> None:
        """Mark the location as visited and display its description."""

        self.visited = True

        print(f"\n========== {self.name.upper()} ==========")
        print(self.description)
