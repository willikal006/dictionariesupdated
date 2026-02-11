# ============================================
# Python Dictionaries Guided Notes
# Run each section one at a time by uncommenting
# ============================================

# ============================================
# Python Dictionaries Guided Notes - Completed
# ============================================

def section01_what_are_dictionaries():
    print("\n--- Section 01: What are Dictionaries ---")
    # 1. Definition: A dictionary is a collection of Key-Value pairs.
    # Syntax: { key1: value1, key2: value2 }

    # Creating a simple dictionary
    student = {
        "name": "Alice",
        "age": 25,
        "is_enrolled": True
    }

    print(f"Full Dictionary: {student}")
    print(f"Type: {type(student)}")

    # Key Takeaway: Keys must be unique and immutable (strings, numbers, tuples).
    # Values can be anything.


def section02_accessing_and_modifying():
    print("\n--- Section 02: Accessing and Modifying ---")
    car = {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    }

    # 1. Accessing values using Square Brackets []
    print(f"Model: {car['model']}")

    # 2. Modifying a value
    car["year"] = 2020
    print(f"Updated Year: {car['year']}")

    # 3. Adding a NEW key-value pair
    car["color"] = "Red"
    print(f"Added Color: {car}")

    # 4. Deleting a key-value pair
    del car["brand"]
    print(f"After deletion: {car}")


def section03_common_methods():
    print("\n--- Section 03: Common Methods ---")
    inventory = {"apples": 10, "bananas": 5, "oranges": 8}

    # 1. .get(key) - Returns None if key doesn't exist (prevents errors)
    print(f"Get apples: {inventory.get('apples')}")
    print(f"Get pears (safe): {inventory.get('pears')}")  # Returns None
    print(f"Get pears (default): {inventory.get('pears', 0)}")  # Returns 0

    # 2. .keys(), .values(), .items()
    print(f"Keys: {list(inventory.keys())}")
    print(f"Values: {list(inventory.values())}")
    print(f"Items: {list(inventory.items())}")

    # 3. .pop(key) - Removes item and returns its value
    bananas = inventory.pop("bananas")
    print(f"Popped bananas: {bananas}")
    print(f"Remaining inventory: {inventory}")


def section04_looping():
    print("\n--- Section 04: Looping ---")
    scores = {"Math": 90, "Science": 85, "English": 88}

    # 1. Looping through Keys (Default behavior)
    print("Keys:", end=" ")
    for subject in scores:
        print(subject, end=" ")
    print()

    # 2. Looping through Values
    print("Values:", end=" ")
    for score in scores.values():
        print(score, end=" ")
    print()

    # 3. Looping through Key-Value pairs (Most common)
    print("Pairs:")
    for subject, score in scores.items():
        print(f" - {subject}: {score}")


def section05_nested_dictionaries():
    print("\n--- Section 05: Nested Dictionaries ---")
    # A dictionary inside a dictionary

    employees = {
        "EMP001": {
            "name": "John",
            "job": "Developer"
        },
        "EMP002": {
            "name": "Sarah",
            "job": "Manager"
        }
    }

    # Accessing nested data
    # To get Sarah's job: go into EMP002, then into job
    sarah_job = employees["EMP002"]["job"]
    print(f"EMP002 Job: {sarah_job}")

    # Adding data to a nested dictionary
    employees["EMP001"]["salary"] = 60000
    print(f"Updated EMP001: {employees['EMP001']}")


def section06_dicts_with_collections():
    print("\n--- Section 06: Dictionaries with Lists ---")
    # 1. List of Dictionaries (Common in JSON/API data)
    users = [
        {"id": 1, "username": "user_one"},
        {"id": 2, "username": "user_two"}
    ]
    print(f"User 1 Name: {users[0]['username']}")

    # 2. Dictionary containing Lists
    library = {
        "SciFi": ["Dune", "Ender's Game"],
        "Fantasy": ["Harry Potter", "The Hobbit"]
    }

    # Access "Dune"
    print(f"First SciFi Book: {library['SciFi'][0]}")

    # Add a book to the list inside the dictionary
    library['Fantasy'].append("Mistborn")
    print(f"Updated Fantasy: {library['Fantasy']}")


def section07_practical_patterns():
    print("\n--- Section 07: Practical Patterns (Frequency Count) ---")
    # Challenge: Count how many times each word appears
    text = ["apple", "banana", "apple", "orange", "banana", "apple"]

    counts = {}

    for fruit in text:
        if fruit in counts:
            counts[fruit] += 1
        else:
            counts[fruit] = 1

    print(f"Raw List: {text}")
    print(f"Frequency Count: {counts}")


# ============================================
# Main Execution Block
# Uncomment the function calls below to run specific sections
# ============================================

if __name__ == "__main__":
    section01_what_are_dictionaries()
    section02_accessing_and_modifying()
    section03_common_methods()
    section04_looping()
    section05_nested_dictionaries()
    section06_dicts_with_collections()
    section07_practical_patterns()
# ============================================
# SECTION 1: What Are Dictionaries?
# ============================================

def run():
    print("=== Section 1: What Are Dictionaries? ===")

    # A dictionary stores data as key-value pairs
    # Syntax: {key: value, key: value, ...}
    player = {
        "name": "Aria",
        "health": 100,
        "attack": 25
    }

    print(player)
    print(f"Player name: {player['name']}")
    print(f"Player health: {player['health']}")

    # You can also create an empty dictionary and add to it
    empty_dict = {}
    print(f"Empty dict: {empty_dict}")

    # Keys must be unique — duplicates overwrite!
    demo = {"a": 1, "b": 2, "a": 99}
    print(f"Duplicate key demo: {demo}")  # "a" is 99, not 1

    # TODO 1: Create a dictionary called "enemy" with the following keys and values:
    #         "name" -> "Goblin"
    #         "health" -> 50
    #         "attack" -> 10
    #         "loot" -> "gold coin"
    #         Print the entire dictionary
    enemy = {
        "name": "Goblin",
        "health": 50,
        "attack": 10,
        "loot": "gold coin"
    }
    print(enemy)

    # TODO 2: Print ONLY the enemy's name using bracket notation
    #         Then print ONLY the enemy's loot
    print(enemy['name'])
    print(enemy['loot'])

# This line allows you to run the function if this file is executed directly
if __name__ == '__main__':
    run()


    # ============================================
    # SECTION 2: Accessing & Modifying Values
    # ============================================

    def run():
        print("=== Section 2: Accessing & Modifying Values ===")

        player = {"name": "Aria", "health": 100, "attack": 25}

        # ── Bracket Access ──
        print(f"Health: {player['health']}")

        # ⚠️ Accessing a missing key crashes with KeyError!
        # print(player["mana"])  # Uncomment to see the error

        # ── Safe Access with .get() ──
        print(f"Mana (bracket would crash): {player.get('mana')}")  # None
        print(f"Mana (with default): {player.get('mana', 0)}")  # 0
        print(f"Health (with .get): {player.get('health', 0)}")  # 100

        # ── Update an existing value ──
        player["health"] = 80
        print(f"After damage: {player['health']}")  # 80

        # ── Add a brand new key ──
        player["mana"] = 50
        print(f"Added mana: {player}")

        # ── Delete a key ──
        del player["attack"]
        print(f"After removing attack: {player}")

        # TODO 1: Create a dictionary called "weapon" with:
        #         "name" -> "Iron Sword", "damage" -> 15, "durability" -> 100
        #         Print the weapon's damage using bracket notation
        weapon = {
            "name": "Iron Sword",
            "damage": 15,
            "durability": 100
        }
        print(weapon["damage"])

        # TODO 2: Use .get() to safely print the weapon's "enchantment" key
        #         with a default value of "None"
        print(weapon.get("enchantment", "None"))

        # TODO 3: Update the weapon's durability to 85 (it took some hits!)
        #         Then add a new key "element" with value "fire"
        #         Print the entire weapon dictionary
        weapon["durability"] = 85
        weapon["element"] = "fire"
        print(weapon)


    if __name__ == '__main__':
        run()# ============================================
# SECTION 3: Common Dictionary Methods
# ============================================

def run():
    print("=== Section 3: Common Dictionary Methods ===")

    player = {
        "name": "Aria",
        "health": 100,
        "attack": 25,
        "defense": 15
    }

    # ── .keys() — get all keys ──
    print(f"Keys: {list(player.keys())}")

    # ── .values() — get all values ──
    print(f"Values: {list(player.values())}")

    # ── .items() — get all (key, value) pairs ──
    print(f"Items: {list(player.items())}")

    # ── "in" operator — check if KEY exists ──
    print(f"Has 'health'? {'health' in player}")   # True
    print(f"Has 'mana'? {'mana' in player}")        # False

    # ⚠️ "in" checks KEYS, not values!
    print(f"Has 100? {100 in player}")              # False (100 is a value, not a key)
    print(f"Has 100 in values? {100 in player.values()}")  # True

    # ── len() — count pairs ──
    print(f"Number of stats: {len(player)}")

    # ── .pop() — remove and return ──
    removed = player.pop("defense")
    print(f"Removed defense: {removed}")
    print(f"Player now: {player}")

    # TODO 1: Create a dictionary called "shop" with:
    #         "health potion" -> 25, "mana potion" -> 30,
    #         "antidote" -> 15, "revive crystal" -> 100
    #         Print all the item names using .keys()
    shop = {
        "health potion": 25,
        "mana potion": 30,
        "antidote": 15,
        "revive crystal": 100
    }
    print(f"Shop items: {list(shop.keys())}")

    # TODO 2: Use the "in" operator to check if "elixir" is in the shop
    #         Then check if "antidote" is in the shop
    #         Print both results with descriptive messages
    print(f"Is elixir available? {'elixir' in shop}")
    print(f"Is antidote available? {'antidote' in shop}")

    # TODO 3: Use .pop() to remove "revive crystal" from the shop
    #         Store the price in a variable and print:
    #         "Bought revive crystal for {price} gold!"
    #         Then print the remaining shop items using .items()
    price = shop.pop("revive crystal")
    print(f"Bought revive crystal for {price} gold!")
    print(f"Remaining shop inventory: {list(shop.items())}")

if __name__ == '__main__':
    run()# ============================================
# SECTION 4: Looping Through Dictionaries
# ============================================

def run():
    print("=== Section 4: Looping Through Dictionaries ===")

    inventory = {"sword": 1, "potion": 5, "shield": 1, "arrow": 20}

    # ── Loop over KEYS (default behavior) ──
    print("--- Keys only ---")
    for item in inventory:
        print(f"  {item}")

    # ── Loop over VALUES ──
    print("\n--- Values only ---")
    for count in inventory.values():
        print(f"  {count}")

    # ── Loop over BOTH with .items() ──
    print("\n--- Keys and Values ---")
    for item, count in inventory.items():
        print(f"  {item}: {count}")

    # ── Practical: Find items with count > 1 ──
    print("\n--- Items with more than 1: ---")
    for item, count in inventory.items():
        if count > 1:
            print(f"  {item} x{count}")

    # TODO 1: Create a dictionary called "stats" with:
    #         "strength" -> 14, "dexterity" -> 18,
    #         "intelligence" -> 10, "charisma" -> 16
    #         Use a for loop with .items() to print each stat like:
    #         "strength: 14"
    stats = {
        "strength": 14,
        "dexterity": 18,
        "intelligence": 10,
        "charisma": 16
    }

    print("\n--- Character Stats ---")
    for stat, value in stats.items():
        print(f"{stat}: {value}")

    # TODO 2: Loop through "stats" and find + print only the stats
    #         that have a value of 15 or higher
    #         Print them like: "HIGH STAT -> dexterity: 18"
    print("\n--- High Stats ---")
    for stat, value in stats.items():
        if value >= 15:
            print(f"HIGH STAT -> {stat}: {value}")

    # TODO 3: Use a loop over stats.values() to calculate and print
    #         the total of all stat values
    #         Hint: create a variable "total = 0" before the loop
    #               and add each value to it inside the loop
    total = 0
    for value in stats.values():
        total += value
    print(f"\nTotal Stats Sum: {total}")

if __name__ == '__main__':
    run()# ============================================
# SECTION 5: Nested Dictionaries
# ============================================

def run():
    print("=== Section 5: Nested Dictionaries ===")

    # A dictionary inside a dictionary!
    party = {
        "warrior": {
            "name": "Kael",
            "health": 150,
            "attack": 40
        },
        "mage": {
            "name": "Lyra",
            "health": 80,
            "attack": 60
        }
    }

    # Access the entire inner dictionary
    print(f"Warrior data: {party['warrior']}")

    # Chain brackets to drill into nested values
    print(f"Warrior name: {party['warrior']['name']}")
    print(f"Mage attack: {party['mage']['attack']}")

    # Modify a nested value
    party["mage"]["health"] = 60
    print(f"Mage took damage! Health: {party['mage']['health']}")

    # Add a new key to an inner dict
    party["warrior"]["shield"] = 30
    print(f"Warrior got a shield: {party['warrior']}")

    # Loop through nested dicts
    print("\n--- Full Party ---")
    for role, stats in party.items():
        print(f"  --- {role} ---")
        for key, val in stats.items():
            print(f"    {key}: {val}")

    # TODO 1: Add a new party member called "healer" with:
    #         "name" -> "Sage", "health" -> 90, "attack" -> 15
    #         Print the healer's name using chained brackets
    party["healer"] = {
        "name": "Sage",
        "health": 90,
        "attack": 15
    }
    print(f"Healer name: {party['healer']['name']}")

    # TODO 2: The healer levels up! Increase the healer's health by 20
    #         and attack by 5 (# ============================================
    # # SECTION 6: Dictionaries + Other Collections
    # # ============================================
    #
    # def run():
    #     print("=== Section 6: Dictionaries + Other Collections ===")
    #
    #     # ── Dict with LIST values ──
    #     inventory = {
    #         "weapons": ["sword", "bow"],
    #         "potions": ["health", "mana", "speed"],
    #         "armor": ["iron helmet"]
    #     }
    #
    #     # Access the list
    #     print(f"Weapons: {inventory['weapons']}")
    #
    #     # Access an item IN the list
    #     print(f"First weapon: {inventory['weapons'][0]}")
    #
    #     # Append to a list value
    #     inventory["weapons"].append("axe")
    #     print(f"After finding axe: {inventory['weapons']}")
    #
    #     # Loop through a dict-of-lists
    #     print("\n--- Full Inventory ---")
    #     for category, items in inventory.items():
    #         print(f"  {category}:")
    #         for item in items:
    #             print(f"    - {item}")
    #
    #     # ── List OF dictionaries ──
    #     enemies = [
    #         {"name": "Goblin", "hp": 30, "xp": 10},
    #         {"name": "Skeleton", "hp": 45, "xp": 20},
    #         {"name": "Dragon", "hp": 500, "xp": 200}
    #     ]
    #
    #     # Access by list index, then dict key
    #     print(f"\nFirst enemy: {enemies[0]['name']}")# ============================================
    # # SECTION 7: Practical Patterns
    # # ============================================
    #
    # def run():
    #     print("=== Section 7: Practical Patterns ===")
    #
    #     # ── Pattern 1: Counting Occurrences ──
    #     print("--- Counting Pattern ---")
    #     loot_drops = ["gold", "gem", "gold", "potion", "gold", "gem", "potion", "potion"]
    #
    #     counts = {}
    #     for item in loot_drops:
    #         if item in counts:
    #             counts[item] += 1
    #         else:
    #             counts[item] = 1
    #
    #     print(f"Loot counts: {counts}")
    #
    #     # ── Pattern 2: Lookup Table ──
    #     print("\n--- Lookup Pattern ---")
    #     element_chart = {
    #         "fire": "Strong vs Ice",
    #         "water": "Strong vs Fire",
    #         "ice": "Strong vs Wind",
    #         "wind": "Strong vs Earth",
    #         "earth": "Strong vs Water"
    #     }
    #
    #     spell = "fire"
    #     advantage = element_chart.get(spell, "Unknown element")
    #     print(f"{spell} -> {advantage}")
    #
    #     # ── Pattern 3: Building from Input ──
    #     print("\n--- Building Pattern ---")
    #     # (We'll demo this with hardcoded values instead of input() for guided notes)
    #     character = {}
    #     character["name"] = "Aria"
    #     character["class"] = "Mage"
    #     character["level"] = 5
    #     print(
