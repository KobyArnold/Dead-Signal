
# Dead Signal - MS539 Core Developer Track
# This file manages random events during exploration.

import random

from player import Player
from location import Location


def random_event(player: Player, location: Location) -> None:
    """Randomly select a hazard or allow the player to remain safe."""

    # Check if the current location contains any hazards.
    if not location.hazards:

        print("The area is quiet. No additional danger detected.")

        return

    # Give the player a 50 percent chance of avoiding a hazard.
    if random.choice([True, False]):

        print("The area is quiet. No additional danger detected.")

    else:

        # Randomly select one of the Hazard objects.
        selected_hazard = random.choice(location.hazards)

        # Apply the selected hazard to the player.
        selected_hazard.apply_effect(player)
