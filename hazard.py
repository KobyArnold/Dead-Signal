
# Dead Signal - MS539 Core Developer Track
# This file represents hazards that can affect the player.

from player import Player


class Hazard:
    """Represent a dangerous event that can affect the player."""

    def __init__(
        self,
        name: str,
        description: str,
        resource: str,
        severity: int
    ) -> None:
        """Create a hazard with its starting attributes."""

        # Store the hazard's information.
        self.name = name
        self.description = description
        self.resource = resource
        self.severity = severity

    def apply_effect(self, player: Player) -> None:
        """Apply the hazard's effect to the player."""

        # Display information about the hazard.
        print(f"\nHAZARD: {self.name}")
        print(self.description)

        # Damage the player if the hazard affects health.
        if self.resource == "health":

            player.take_damage(self.severity)

            print(f"You lost {self.severity} health.")

        # Increase security if the hazard affects the security alert.
        elif self.resource == "security":

            player.change_resource("security", self.severity)

            print(f"Security alert increased by {self.severity}.")
