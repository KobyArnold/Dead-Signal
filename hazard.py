# Dead Signal - Hazard Class
# This file manages dangerous events that can
# negatively affect the player's resources.

from player import Player
from display import display_message


class Hazard:

    def __init__(
        self,
        name: str,
        description: str,
        resource: str,
        severity: int
    ) -> None:
        """Initialize a hazard and its effects."""

        self.name = name
        self.description = description
        self.resource = resource
        self.severity = severity

    def apply_effect(self, player: Player) -> None:
        """Apply the hazard's effect to the player."""

        # Display the hazard using Rich's danger formatting.
        display_message(
            f"HAZARD: {self.name}",
            "danger"
        )

        display_message(self.description, "warning")

        # Some hazards cause damage to the player.
        if self.resource == "health":

            player.take_damage(self.severity)

            display_message(
                f"Health decreased by {self.severity}.",
                "danger"
            )

        # Other hazards increase the security alert level.
        elif self.resource == "security":

            player.change_resource(
                "security",
                self.severity
            )

            display_message(
                f"Security alert increased by {self.severity}.",
                "danger"
            )