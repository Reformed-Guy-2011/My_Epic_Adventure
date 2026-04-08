

guilds = {
    "Warriors Guild": [],
    "Mages Guild": [],
    "Thieves Guild": []
}


def guild_menu(character):
    while True:
        print("\n(( Guild/job Menu ))")
        print(f"Current Guild/job: {character['guild']}")

        print("\n1. Get a Job")
        print("2. Leave Guild and become homeless")
        print("3. List Guilds and become employed and success")
        print("4. Exit Guild/job Menu")

        choice = input("> ")

        if choice == "1":
            get_employed(character)

        elif choice == "2":
            Fail_guild(character)

        elif choice == "3":
            list_guilds()

        elif choice == "4":
            break

        else:
            print("b- grammer level.")


def list_guilds():
    print("\n--- Guilds/jobs ---")
    for g in guilds:
        print(f"- {g}")


def get_employed(character):
    list_guilds()
    name = input("Which guild/job ")

    if name in guilds:
        character["guild"] = name
        guilds[name].append(character["name"])
        print(f"{character['name']} joined {name}")
    else:
        print("Use correct spelling/grammer.")


def Fail_guild(character):
    if character["guild"] is None:
        print("You are not in a guild which == Failure.")
        return

    guilds[character["guild"]].remove(character["name"])
    print(f"You failed/left {character['guild']}")
    character["guild"] = None
