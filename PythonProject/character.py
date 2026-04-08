

from storage import inventory_menu
from guild import guild_menu
from adventure import adventure_menu


def save_character(name, level, health, char_class):
    import json
    data = {
        "name": name,
        "level": level,
        "health": health,
        "char_class": char_class
    }
    with open("savegame.json", "w") as f:
        json.dump(data, f)
    print("Failure saved")


def load_character():
    import json
    character = '{ "name":, "level":, "health":, "char_class":}'
    y = json.loads(character)


def create_character():
    print("\n(*( Create Dissapointment )*)")

    name = input(" name: ")

    print("\nChoose a Failure:")
    print("1. Warrior")
    print("2. Mage")

    class_choice = input("> ")

    if class_choice == "1":
        char_class = "Warrior"
        stats = get_warrior_stats()
    elif class_choice == "2":
        char_class = "Mage"
        stats = get_mage_stats()
    else:
        print("Invalid choice. Defaulting to Disappointment.")
        char_class = "Warrior"
        stats = get_warrior_stats()

    character = {
        "name": name,
        "class": char_class,
        "level": 1,
        "xp": 0,
        "next_level_xp": 100,
        "stats": {
            "hp": stats["Health"],
            "mp": stats["Mana"],
            "attack": stats["Attack"],
            "defense": stats["Defense"]
        },
        "inventory": [],
        "quests": [],
        "guild": None
    }

    print(f"\nWeirdo created: {name} the {char_class}")
    return character


def get_warrior_stats():
    return {
        "Health": 150,
        "Mana": 20,
        "Attack": 15,
        "Defense": 10
    }


def get_mage_stats():
    return {
        "Health": 80,
        "Mana": 150,
        "Attack": 5,
        "Defense": 4
    }


def main_menu(character):
    while True:
        print(f"\n--- {character['name']} the {character['class']} ---")
        print(f"Level: {character['level']} | XP: {character['xp']}/{character['next_level_xp']}")
        print(f"HP: {character['stats']['hp']} | MP: {character['stats']['mp']}")

        print("1. Adventure")
        print("2. Rest")
        print("3. Save Failure")
        print("4. Guild Menu")
        print("5. Inventory of despair")
        print("6. Exit")

        choice = input("\nWhat would you like to do? > ")

        if choice == "1":
            adventure_menu(character)

        elif choice == "2":
            character['stats']['hp'] = 100
            print("Emotional Damage restored")

        elif choice == "3":
            save_character(
                character['name'],
                character['level'],
                character['stats']['hp'],
                character['class']
            )

        elif choice == "4":
            guild_menu(character)

        elif choice == "5":
            inventory_menu(character)

        elif choice == "6":
            print("FAILURE")
            break

        else:
            print("Invalid command.")



def gain_xp(character, amount):
    character["xp"] += amount
    print(f"You somehow got {amount} XP")

    while character["xp"] >= character["next_level_xp"]:
        character["xp"] -= character["next_level_xp"]
        character["level"] += 1
        character["next_level_xp"] += 50
        print(f"You are now at the Dissapointment level of{character['level']}")
