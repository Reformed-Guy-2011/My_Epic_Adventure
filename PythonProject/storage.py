

def menu_of_items(character):
    print("\n- - Inventory Normal Edition- -")

    if "inventory" not in character:
        character["inventory"] = []

    if not character["inventory"]:
        print("Your inventory is empty and sad.")
    else:
        for i, item in enumerate(character["inventory"]):
            print(f"{i+1}. {item}")


def add_item(character, item):
    if "inventory" not in character:
        character["inventory"] = []

    character["inventory"].append(item)
    print(f"{item} added to your inventory.")


def remove_item(character, index):
    if "inventory" not in character:
        character["inventory"] = []

    try:
        item = character["inventory"].pop(index)
        print(f"{item} removed from your inventory.")
    except:
        print("Invalid.")


def inventory_menu(character):
    if "inventory" not in character:
        character["inventory"] = []

    while True:
        print("\n(( Inventory Menu ))")
        menu_of_items(character)

        print("\n1. Add an Item")
        print("2. Remove an Item")
        print("3. Exit Inventory")

        choice = input("> ")

        if choice == "1":
            item_name = input("Item name: ")
            add_item(character, item_name)

        elif choice == "2":
            slot = input("what items would you like to destroy")
            if slot.isdigit():
                remove_item(character, int(slot) - 1)
            else:
                print("Invalid.")

        elif choice == "3":
            break

        else:
            print("Invalid.")
