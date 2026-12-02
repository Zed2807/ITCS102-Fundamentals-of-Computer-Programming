# ===== DATA: nested dictionary (Domain > Subtopic > Object: [detail_1, detail_2]) =====
earth = ["Third planet from the Sun", "One natural moon (Luna)"]
mars = ["Fourth planet from the Sun", "Thin CO2 atmosphere and polar ice"]
jupiter = ["Largest planet in the Solar System", "Great Red Spot storm and 95+ moons"]

milky_way = ["Barred spiral galaxy", "Contains 100-400 billion stars"]
andromeda = ["Nearest major spiral galaxy", "On a collision course in ~4.5 billion years"]

hubble = ["Low-Earth orbit optical/UV telescope", "Launched in 1990"]
jwst = ["Infrared space telescope at Sun-Earth L2", "Gold-coated 6.5m primary mirror"]

terrestrial = {"Earth": earth, "Mars": mars}
gas_giants = {"Jupiter": jupiter}
local_group = {"Milky Way": milky_way, "Andromeda": andromeda}
space_telescopes = {"Hubble": hubble, "James Webb": jwst}

planets = {"Terrestrial": terrestrial, "Gas Giants": gas_giants}
deep_space = {"Galaxies": local_group, "Observatories": space_telescopes}

astronomy = {"Solar System": planets, "Deep Space": deep_space}


# ===== FUNCTIONS: each one does ONE job =====

def choose(dictionary, label, allow_new=False):
    """Show the keys as a numbered menu and return the one the user picks.
    If allow_new is True, option 0 lets the user make a new one."""
    options = []
    for key in dictionary:
        options.append(key)
    if allow_new:
        print("  0 - (new " + label + ")")
    for i in range(len(options)):
        print(" ", i + 1, "-", options[i])

    while True:
        try:
            number = int(input("Enter the " + label + " number: "))
        except ValueError:
            print("Numbers only.")
            continue
        if allow_new and number == 0:
            new_key = input("Name of the new " + label + ": ")
            dictionary[new_key] = {}
            return new_key
        if number >= 1 and number <= len(options):
            return options[number - 1]
        print("No such number. Try again.")


def show_object(name, info):
    """Print one object's name, overview and key feature."""
    print("    " + name)
    print("      Overview:", info[0])
    print("      Key Feature:", info[1])


def explore_group():
    """Let the user pick a domain, then a group, then an object."""
    print("Which domain?")
    domain = choose(astronomy, "domain")
    print("Which group in", domain + "?")
    group = choose(astronomy[domain], "group")
    objects = astronomy[domain][group]
    print("Welcome to", group, "- entries here:")
    for name in objects:
        print("  *", name)
    print("Which object do you want to inspect?")
    name = choose(objects, "object")
    show_object(name, objects[name])


def show_all():
    """Print every domain, group and object."""
    for domain, groups in astronomy.items():
        print(domain)
        for group, objects in groups.items():
            print("  " + group)
            for name, info in objects.items():
                show_object(name, info)


def count_objects():
    """Return how many objects there are in total."""
    count = 0
    for groups in astronomy.values():
        for objects in groups.values():
            count = count + len(objects)
    return count


def search_object(search):
    """Print where an object is located, or 'not found'."""
    found = False
    for domain, groups in astronomy.items():
        for group, objects in groups.items():
            if search in objects:
                print(search, "is in", group, "(" + domain + ")")
                show_object(search, objects[search])
                found = True
    if not found:
        print(search, "not found.")


def add_object():
    """Ask where the object belongs, then store it in the right place."""
    print("Where does the object belong?")
    domain = choose(astronomy, "domain", allow_new=True)
    print("Which group in", domain + "?")
    group = choose(astronomy[domain], "group", allow_new=True)
    name = input("Object name: ")
    overview = input("Overview: ")
    key_feature = input("Key feature: ")
    astronomy[domain][group][name] = [overview, key_feature]
    print(name, "was saved in", domain, "/", group)


# ===== MAIN PROGRAM: the while loop just CALLS the functions =====
while True:
    print()
    print("===== ASTRONOMY DATABASE =====")
    print("1. Explore a group")
    print("2. Show everything")
    print("3. Search an object")
    print("4. Add an object")
    print("5. Count objects")
    print("6. Exit")
    choice = input("Choice: ")

    if choice == "1":
        explore_group()
    elif choice == "2":
        show_all()
    elif choice == "3":
        name = input("Object name: ")
        search_object(name)
    elif choice == "4":
        add_object()
    elif choice == "5":
        print("Total objects:", count_objects())
    elif choice == "6":
        print("Clear skies!")
        break
    else:
        print("Invalid choice. Enter 1 to 6.")