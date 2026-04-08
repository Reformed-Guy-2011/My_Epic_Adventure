

from storage import add_item
from Spells import throw_spell



monsters = [
    {"name": "Steven He", "hp": 300, "attack": 5, "xp": 40000, "loot": "Disappointment"},
    {"name": "Cat", "hp": 40, "attack": 7, "xp": 30, "loot": "pet dog"},
    {"name": "Igris", "hp": 70, "attack": 10, "xp": 1000, "loot": "Shadow"},
    {"name": "Iron", "hp": 50, "attack": 10, "xp": 40, "loot": "war hammer"},
    {"name": "Coffee", "hp": 10, "attack": 10, "xp": 40, "loot": "decaf"},
]


def random_enimy(monster_name=None):
    import random

    if monster_name is None:
        return monsters[random.randint(0, len(monsters)-1)].copy()

    for m in monsters:
        if m["name"].lower() == monster_name.lower():
            return m.copy()

    return monsters[0].copy()




def battle(character, monster_name=None):
    monster = random_enimy(monster_name)

    print(f"\nA wild {monster['name']} has appeared")

    while monster["hp"] > 0 and character["stats"]["hp"] > 0:
        print(f"\nYour HP: {character['stats']['hp']}")
        print(f"{monster['name']} HP: {monster['hp']}")

        print("\n1. Attack with slipper")
        print("2. Cast Spell")
        print("3. Run and be a dissapointment")

        choice = input("> ")


        if choice == "1":
            dmg = character["stats"]["attack"]
            monster["hp"] -= dmg
            print(f"You wacked the {monster['name']} and did {dmg} emotional damage..")


        elif choice == "2":
            dmg = throw_spell(character)
            if dmg is None:
                continue
            monster["hp"] -= dmg


        elif choice == "3":
            print("Failure...")
            return False


        if monster["hp"] > 0:
            character["stats"]["hp"] -= monster["attack"]
            print(f"The {monster['name']} hits you for {monster['attack']} damage!")


    if character["stats"]["hp"] <= 0:
        print("You Failed...")
        return False

    
    print(f"\nYou Hospitalised  {monster['name']}!")

    from character import gain_xp
    gain_xp(character, monster["xp"])

    add_item(character, monster["loot"])
    return True



quests = [
    {
        "title": "Find the Lost TV remote",
        "type": "simple",
        "reward": "remote",
        "xp": 67
    },
    {
        "title": "Dodge Bullet",
        "type": "simple",
        "reward": "The Matrix",
        "xp": 49
    },
    {
        "title": "fight Steven He",
        "type": "battle",
        "monster": "Steven He",
        "count": 1,
        "reward": "Disappointment",
        "xp": 40000
    },
    {
        "title": "Slay Igris",
        "type": "battle",
        "monster": "Igris",
        "count": 3,
        "reward": "Shadow",
        "xp": 1000
    }
]




def adventure_menu(character):
    while True:
        print("\n(( Solo Leveling Menu ))")
        print("1. View Failures")
        print("2. Start Failure")
        print("3. Exit Disappointment")

        choice = input("> ")

        if choice == "1":
            quests_list()

        elif choice == "2":
            quest_start(character)

        elif choice == "3":
            break

        else:
            print("Why you Fail Options?")


def quests_list():
    print("\n--- Boring Quests ---")
    for i, q in enumerate(quests):
        print(f"{i+1}. {q['title']} (Reward: {q['reward']}, XP: {q['xp']})")


def quest_start(character):
    quests_list()
    choice = input("Which quest? ")

    if not choice.isdigit():
        print("Invalid input.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(quests):
        print("Invalid quest.")
        return

    quest = quests[index]

    print(f"\nQuest initiated: {quest['title']}")

    if quest["type"] == "simple":
        quest_finish(character, quest)
        return

    if quest["type"] == "battle":
        for i in range(quest["count"]):
            print(f"\nFight {i+1}/{quest['count']}")
            success = battle(character, quest["monster"])
            if not success:
                print("failure.")
                return

        quest_finish(character, quest)


def quest_finish(character, quest):
    print(f"\ncompleted: {quest['title']}")


    from character import gain_xp
    gain_xp(character, quest["xp"])

    add_item(character, quest["reward"])
