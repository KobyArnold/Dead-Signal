
# Dead Signal - MS539 Core Developer Track
# This file creates the objects that the player can collect.


class Item:
    """Represent an item that can be collected by the player."""

    def __init__(
        self,
        name: str,
        description: str,
        category: str,
        value: int
    ) -> None:
        """Create an item with its starting attributes."""

        # Store the item's information.
        self.name = name
        self.description = description
        self.category = category
        self.value = value

    def show_details(self) -> None:
        """Display information about the item."""

        print(f"{self.name}: {self.description}")
