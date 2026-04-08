

SPELL_DATA = {
    "Fireball": {"mana": 200, "dmg": 500, "level_requirement": 5},
    "Meteor": {"mana": 100, "dmg": 200, "level_requirement": 20},
    "Emotional Damage": {"mana": 10, "dmg": 100, "level_requirement": 1},
    "Splash": {"mana": 0, "dmg": 1, "level_requirement": 1},
    "Sun Burn": {"mana": 23, "dmg": 15, "level_requirement": 7},
    "Pain": {"mana": 8, "dmg": 13, "level_requirement": 1},
    "Disappointment": {"mana": 0, "dmg": 67, "level_requirement": 23},
    "Dance": {"mana": 5, "dmg": 10, "level_requirement": 4},
    "Average": {"mana": 30, "dmg": 100, "level_requirement": 2},
    "Summon (Nuke)": {"mana": 5000, "dmg": 1000000, "level_requirement": 1},
    "orbital strike cannon": {"mana": 600, "dmg": 1000, "level_requirement": 40},
    "Billy Joel": {"mana": 12, "dmg": 8, "level_requirement": 3},
    "Summon Jin woo": {"mana": 800, "dmg": 1000, "level_requirement": 100},
    "Summon igris": {"mana": 180, "dmg": 300, "level_requirement": 80},
    "IDK": {"mana": 0, "dmg": 0, "level_requirement": 1},
    "Magic missiles": {"mana": 5, "dmg": 10, "level_requirement": 1},
}


def throw_spell(character):
    print("\n Spell Menu :) ")


    for i, spell in enumerate(SPELL_DATA.keys()):
        print(f"{i+1}. {spell}")

    choice = input("> ")

    if not choice.isdigit():
        print("Invalid grammar.")
        return None

    index = int(choice) - 1
    spell_names = list(SPELL_DATA.keys())

    if index < 0 or index >= len(spell_names):
        print("Invalid grammar.")
        return None

    spell_name = spell_names[index]
    spell = SPELL_DATA[spell_name]


    if character["level"] < spell["level_requirement"]:
        print("You are not of a high enough level to cast this .")
        return None


    if character["stats"]["mp"] < spell["mana"]:
        print("Not enough mana.")
        return None


    character["stats"]["mp"] -= spell["mana"]
    print(f"You cast {spell_name} for {spell['dmg']} damage!")

    return spell["dmg"]

