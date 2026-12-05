# Dead Signal - Location Class
# This file manages the different locations that
# the player can explore inside the facility.

from item import Item
from hazard import Hazard
from display import display_message


class Location:

    def __init__(
        self,
        name: str,
        description: str
    ) -> None:
        """Initialize a location and its properties."""

        self.name = name
        self.description = description

        # Store the available exits for this location.
        self.exits: dict[str, str] = {}

        # Store items that can be collected.
        self.items: dict[str, Item] = {}

        # Store hazards that can occur in this location.
        self.hazards: list[Hazard] = []

        self.visited = False

    def add_exit(
        self,
        choice: str,
        destination: str
    ) -> None:
        """Add an available exit to the location."""

        self.exits[choice] = destination

    def add_item(
        self,
        locker: str,
        item: Item
    ) -> None:
        """Place an item inside a locker."""

        self.items[locker] = item

    def remove_item(self, locker: str) -> Item:
        """Remove and return an item from a locker."""

        return self.items.pop(locker)

    def add_hazard(self, hazard: Hazard) -> None:
        """Add a possible hazard to the location."""

        self.hazards.append(hazard)

    def enter(self) -> None:
        """Mark the location as visited and display its details."""

        self.visited = True

        display_message(
            f"\nLOCATION: {self.name}",
            "info"
        )

        display_message(self.description)