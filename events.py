# Dead Signal - Random Events
# This file manages random events that can happen
# while the player explores the facility.

import random

from player import Player
from location import Location
from display import display_message


def random_event(
    player: Player,
    location: Location
) -> None:
    """Determine whether a random hazard occurs."""

    # If the location has no hazards, nothing happens.
    if not location.hazards:

        display_message(
            "The area remains quiet.",
            "info"
        )

        return

    # Give the player a 50 percent chance of avoiding a hazard.
    if random.choice([True, False]):

        display_message(
            "No hazards were detected.",
            "success"
        )

        return

    # Randomly select one of the location's hazards.
    selected_hazard = random.choice(location.hazards)

    display_message(
        "WARNING: Unexpected event detected!",
        "warning"
    )

    # Apply the selected hazard to the player.
    selected_hazard.apply_effect(player)