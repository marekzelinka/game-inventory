"""
Game inventroy store system.
"""

from events.inventory import Inventory
from events.store import EventStore


def main():
    store = EventStore[str]()
    inventory = Inventory(store)

    inventory.add_item("sword")
    inventory.add_item("potion")
    inventory.add_item("bow")
    inventory.add_item("shield")
    inventory.add_item("torch")
    inventory.remove_item("potion")

    print(
        inventory.get_items()
    )  # [('sword', 1), ('bow', 1), ('shield', 1), ('torch', 1)]


if __name__ == "__main__":
    main()
