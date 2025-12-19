"""
Game inventroy store system.
"""

from events.event_store import EventStore
from events.inventory import Inventory
from events.item import Item
from events.projections import (
    get_inventory_rarity_counts,
    get_item_origins,
    get_most_collected_items,
    get_recent_activity,
)


def main():
    # Create reusable item collection
    castle_sword = Item(name="sword", rarity="rare", origin="castle", weight=3)
    dungeon_sword = Item(name="sword", rarity="rare", origin="dungeon", weight=3)
    potion = Item(name="potion", rarity="common", origin="village", weight=1)
    bow = Item(name="bow", rarity="uncommon", origin="forest", weight=2)
    torch = Item(name="torch", rarity="common", origin="dungeon", weight=1)
    scroll = Item(name="scroll", rarity="epic", origin="tower", weight=1)

    store = EventStore[Item]()
    inventory = Inventory(store, capacity_limit=15)

    # Add items to inventory
    inventory.add_item(castle_sword)
    inventory.add_item(dungeon_sword)
    inventory.add_item(potion)
    inventory.add_item(potion)
    inventory.add_item(bow)
    inventory.add_item(torch)
    inventory.add_item(scroll)

    # Remove some items from the inventory
    inventory.remove_item(potion)
    inventory.remove_item(scroll)

    # undo last action
    inventory.undo_last_action()

    print("\n= Current Inventory =")
    for name, count in inventory.get_items():
        print(f"{name}: {count}")

    print("\n==Swords in inventory==")
    print(f"Count: {inventory.get_count('sword')}")

    # Show projections
    events = store.events
    print("\n= Projections =")

    print("\n== Most Collected Items ==")
    for name, count in get_most_collected_items(events):
        print(f"{name}: {count}x")

    print("\n== Item Origins ==")
    origins = get_item_origins(events)
    for name, origin_set in origins.items():
        origin_list = ", ".join(sorted(origin_set))
        print(f"{name}: {origin_list}")

    print("\n== Recent Activity ==")
    for entry in get_recent_activity(events):
        print(entry)

    print("\n== Inventory Quality ==")
    for rarity, count in get_inventory_rarity_counts(events):
        print(f"{rarity}: {count}x")


if __name__ == "__main__":
    main()
