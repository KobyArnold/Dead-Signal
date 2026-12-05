# Dead Signal - Item Class
# This file manages the items that the player can
# collect and use throughout the game.

from display import display_message


class Item:

    def __init__(
        self,
        name: str,
        description: str,
        category: str,
        value: int
    ) -> None:
        """Initialize an item and its properties."""

        self.name = name
        self.description = description
        self.category = category
        self.value = value

    def show_details(self) -> None:
        """Display information about the item."""

        display_message(f"{self.name}: {self.description}")