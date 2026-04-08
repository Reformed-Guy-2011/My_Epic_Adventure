

from character import create_character, load_character, main_menu
from adventure import adventure_menu
from Spells import SPELL_DATA

choice = input("1. New Game\n2. Load Game\n> ")

if choice == "1":
    character = create_character()
    main_menu(character)

elif choice == "2":
    character = load_character()
    if character:
        main_menu(character)











