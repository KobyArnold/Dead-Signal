# Dead Signal - Game World
# This file manages the game locations, exploration,
# item collection, security terminal, network restoration,
# and the emergency exit.

from player import Player
from item import Item
from location import Location
from hazard import Hazard
from events import random_event

from display import display_menu, display_message


def create_world() -> dict[str, Location]:
    """Create the game world and its locations."""

    # Create each location inside the research facility.
    hallway_location = Location(
        "Main Hallway",
        "A dark hallway connects several areas of the facility."
    )

    storage_location = Location(
        "Storage Room",
        "Several lockers contain equipment and supplies."
    )

    terminal_location = Location(
        "Security Terminal",
        "A damaged security terminal controls facility access."
    )

    server_location = Location(
        "Server Room",
        "The main network servers have stopped functioning."
    )

    exit_location = Location(
        "Emergency Exit",
        "The emergency exit is controlled by the facility network."
    )

    # Connect the main hallway to the other locations.
    hallway_location.add_exit("1", "Security Terminal")
    hallway_location.add_exit("2", "Storage Room")
    hallway_location.add_exit("3", "Server Room")
    hallway_location.add_exit("4", "Emergency Exit")

    # Allow each location to return to the main hallway.
    storage_location.add_exit("back", "Main Hallway")
    terminal_location.add_exit("back", "Main Hallway")
    server_location.add_exit("back", "Main Hallway")
    exit_location.add_exit("back", "Main Hallway")

    # Create the items that the player can collect.
    keycard = Item(
        "Level 2 Keycard",
        "Unlocks the security terminal.",
        "access",
        0
    )

    medical_kit = Item(
        "Medical Kit",
        "Restores up to 25 health.",
        "medical",
        25
    )

    repair_tools = Item(
        "Repair Tools",
        "Repairs the main network.",
        "equipment",
        0
    )

    # Place each item inside a storage room locker.
    storage_location.add_item("1", keycard)
    storage_location.add_item("2", medical_kit)
    storage_location.add_item("3", repair_tools)

    # Create hazards that can occur during exploration.
    electrical_sparks = Hazard(
        "Electrical Sparks",
        "Damaged wiring erupts in sparks!",
        "health",
        10
    )

    security_alarm = Hazard(
        "Security Alarm",
        "A motion sensor activates!",
        "security",
        10
    )

    # Add the hazards to the storage room.
    storage_location.add_hazard(electrical_sparks)
    storage_location.add_hazard(security_alarm)

    # Store all locations inside a dictionary.
    world = {
        "Main Hallway": hallway_location,
        "Storage Room": storage_location,
        "Security Terminal": terminal_location,
        "Server Room": server_location,
        "Emergency Exit": exit_location
    }

    return world


def get_choice(
    prompt: str,
    options: tuple[str, ...]
) -> str:
    """Collect and validate the player's menu selection."""

    # Continue asking until the player enters a valid option.
    while True:

        choice = input(prompt).strip()

        if choice in options:

            return choice

        display_message(
            "Invalid selection. Please try again.",
            "warning"
        )


def spend_time(
    player: Player,
    minutes: int,
    action: str
) -> bool:
    """Consume time and report whether the mission can continue."""

    # Store the player's remaining time before the action.
    previous = player.time

    # Reduce the player's remaining time.
    player.change_resource("time", -minutes)

    # Calculate the actual amount of time that was consumed.
    # This prevents displaying incorrect values when time reaches zero.
    time_consumed = previous - player.time

    display_message(
        f"{action} consumed {time_consumed:g} minutes.",
        "warning"
    )

    # Stop the action if the facility enters permanent lockdown.
    if player.time <= 0:

        display_message(
            "Permanent lockdown activated!",
            "danger"
        )

        return False

    # Allow the action to continue if time remains.
    return True


def search_locker(
    player: Player,
    location: Location,
    locker: str
) -> None:
    """Allow the player to search a storage room locker."""

    # Prevent the player from collecting the same item twice.
    if locker not in location.items:

        display_message(
            "This locker has already been searched.",
            "warning"
        )

        return

    # Searching a locker consumes five minutes.
    # Stop the search if the player runs out of time.
    if not spend_time(player, 5, "Searching the locker"):

        return

    # Retrieve the item from the selected locker.
    item = location.items[locker]

    # Add the item to the player's inventory.
    if player.add_item(item):

        location.remove_item(locker)

        display_message(
            f"ITEM COLLECTED: {item.name}",
            "success"
        )

        item.show_details()

    # Searching a locker can trigger a random event.
    random_event(player, location)


def storage_room(
    player: Player,
    location: Location
) -> None:
    """Allow the player to explore the storage room."""

    # Continue exploring while the mission is still active.
    while player.mission_result() == "ONGOING":

        display_menu(
            "Storage Room",
            {
                "1": "Search Locker 1",
                "2": "Search Locker 2",
                "3": "Search Locker 3",
                "4": "Return to Main Hallway"
            }
        )

        choice = get_choice(
            "Choose (1-4): ",
            ("1", "2", "3", "4")
        )

        # Return to the hallway when option four is selected.
        if choice == "4":

            display_message(
                "Returning to the main hallway."
            )

            return

        # Search the selected locker.
        search_locker(player, location, choice)


def security_terminal(player: Player) -> None:
    """Allow the player to restore the security terminal."""

    # The player must have the keycard to access the terminal.
    if not player.has_item("Level 2 Keycard"):

        display_message(
            "ACCESS DENIED: Level 2 Keycard required.",
            "danger"
        )

        return

    # Prevent the terminal from being restored multiple times.
    if player.terminal_restored:

        display_message(
            "The security terminal has already been restored.",
            "warning"
        )

        return

    display_message(
        "Level 2 Keycard accepted.",
        "success"
    )

    display_message(
        "Restoring the security terminal..."
    )

    # Restoring the terminal consumes ten minutes.
    # Stop the restoration if the player runs out of time.
    if not spend_time(player, 10, "Restoring the terminal"):

        return

    # Store the previous security alert level.
    previous = player.security

    # Restoring the terminal reduces the security alert level.
    player.change_resource("security", -5)

    # Mark the first mission objective as completed.
    player.terminal_restored = True

    display_message(
        "SECURITY TERMINAL RESTORED",
        "success"
    )

    # Display the actual amount of security that was reduced.
    display_message(
        f"Security alert decreased by {previous - player.security:g}.",
        "success"
    )

    display_message(
        "Server room access has been unlocked.",
        "success"
    )


def server_room(player: Player) -> None:
    """Allow the player to restore the facility network."""

    # The security terminal must be restored first.
    if not player.terminal_restored:

        display_message(
            "ACCESS DENIED: The server room is locked.",
            "danger"
        )

        display_message(
            "Restore the security terminal first.",
            "warning"
        )

        return

    # The player needs repair tools to restore the network.
    if not player.has_item("Repair Tools"):

        display_message(
            "Repair Tools are required to restore the network.",
            "warning"
        )

        return

    # Prevent the network from being restored multiple times.
    if player.network_restored:

        display_message(
            "The network has already been restored.",
            "warning"
        )

        return

    display_message(
        "Repair Tools detected.",
        "success"
    )

    display_message(
        "Restoring the facility network..."
    )

    # Repairing the network consumes ten minutes.
    # Stop the repair if the player runs out of time.
    if not spend_time(player, 10, "Repairing the network"):

        return

    # Store the previous system integrity.
    previous = player.integrity

    # Restore the remaining system integrity.
    player.change_resource("integrity", 24.5)

    # Mark the second mission objective as completed.
    player.network_restored = True

    display_message(
        "NETWORK RESTORED",
        "success"
    )

    # Calculate the actual amount of integrity restored.
    integrity_restored = player.integrity - previous

    display_message(
        f"System integrity increased by "
        f"{integrity_restored:g} percentage points.",
        "success"
    )

    display_message(
        "The emergency exit has been unlocked.",
        "success"
    )


def emergency_exit(player: Player) -> None:
    """Allow the player to escape the facility."""

    # The player cannot escape until the network is restored.
    if not player.network_restored:

        display_message(
            "ACCESS DENIED: Emergency exit locked.",
            "danger"
        )

        display_message(
            "Restore the facility network before escaping.",
            "warning"
        )

        return

    # Mark the player as having successfully escaped.
    player.escaped = True

    display_message(
        "Emergency exit unlocked.",
        "success"
    )

    display_message(
        "You have successfully escaped the facility!",
        "success"
    )


def hallway(
    player: Player,
    world: dict[str, Location]
) -> bool:
    """Manage exploration from the main hallway."""

    # Retrieve the main hallway from the game world.
    location = world["Main Hallway"]

    player.move_to(location.name)

    location.enter()

    # Display the available exploration options using Rich.
    display_menu(
        "Main Hallway",
        {
            "1": "Security Terminal",
            "2": "Storage Room",
            "3": "Server Room",
            "4": "Emergency Exit",
            "5": "View Player Status",
            "6": "Use Medical Kit",
            "7": "End Exploration"
        }
    )

    choice = get_choice(
        "Choose (1-7): ",
        ("1", "2", "3", "4", "5", "6", "7")
    )

    # Check whether the player selected another location.
    if choice in location.exits:

        destination_name = location.exits[choice]

        destination = world[destination_name]

        # Prevent the player from entering a locked server room.
        if choice == "3" and not player.terminal_restored:

            server_room(player)

            return True

        # Traveling to another location consumes two minutes.
        # This makes unnecessary exploration more dangerous
        # and allows the player to naturally run out of time.
        if not spend_time(player, 2, "Travel"):

            return True

        # Move the player to the selected location.
        player.move_to(destination.name)

        destination.enter()

        # Perform the interaction for the selected location.
        if choice == "1":

            security_terminal(player)

        elif choice == "2":

            storage_room(player, destination)

        elif choice == "3":

            server_room(player)

        elif choice == "4":

            emergency_exit(player)

        # Return to the hallway if the mission is still active.
        # Returning does not consume additional time.
        if player.mission_result() == "ONGOING":

            player.move_to(destination.exits["back"])

    # Display the player's resources and inventory.
    # Viewing the player's status does not consume time.
    elif choice == "5":

        player.show_status()

    # Allow the player to use a medical kit.
    elif choice == "6":

        if player.use_medkit():

            display_message(
                "Medical Kit successfully used.",
                "success"
            )

            display_message(
                f"Current health: {player.health}/100",
                "success"
            )

        else:

            display_message(
                "Medical Kit unavailable or health is already full.",
                "warning"
            )

    # End exploration and return to the main game loop.
    elif choice == "7":

        display_message(
            "You have chosen to end exploration.",
            "warning"
        )

        return False

    # Continue the game.
    return True