# ITSS 3311 - Assignment 5: Hero Builder Toolkit /// Assignment 6: Hero Builder Part 2
# Abdulsami Ahmed
# Date: 10/5/2026 -- 10/12/2026
# File: hero_builder.py

# This is a simple hero builder toolkit that allows users to create heroes, roll for damage, and level up their characters. The program provides a menu-driven interface for user interaction.

import re
import random
def create_hero(name, role="Warrior"):
    return name + " the " + role
def roll_damage(weapon, bonus=0):
    base = random.randint(1, 10)
    total = base + bonus
    message = weapon + " deals " + str(base) + " + " + str(bonus) + " bonus = " + str(total) + " damage!"
    return total, message
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    # Checks if the XP earned is enough to reach the next level
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level

# Assignment 6: Hero Builder Part 2
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", code))
def is_valid_email(email):
    return bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email))
loaded = False
try:
    with open("hero_save.txt", "r") as f:
        line = f.read()
    choice = input("Saved hero found. Load it? (Y/N): ")

    if choice.upper() == "Y":
        name, role, hero_id, email = line.strip().split(",")
        print("Welcome back, " + name + " the " + role + "!")
        print("ID: " + hero_id + ", Email: " + email)
        loaded = True

except FileNotFoundError:
    print("No saved hero found. Let's create one!")

if not loaded:
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid ID -- use 3 letters followed by 3 digits.")
        hero_id = input("Enter hero ID: ")

    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email -- try again.")
        email = input("Enter guild email: ")

    role = "Warrior"

    description = create_hero(name)
    print(description + " has entered the realm!")

    # Saves hero information to a text file
    with open("hero_save.txt", "w") as f:
        f.write(name + "," + role + "," + hero_id + "," + email)
    print("Hero saved!")

playing = True

while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter hero name: ")
        default_role = input("Use default role (Warrior)? (Y/N): ")
        if default_role.upper() == "Y":
            hero = create_hero(name)
        else:
            role = input("Enter role: ")
            hero = create_hero(name, role)
        print(hero + " has entered the realm!")
    elif choice == "2":
        weapon = input("Enter weapon: ")
        default_bonus = input("Use default bonus (0)? (Y/N): ")
        if default_bonus.upper() == "Y":
            total, message = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            total, message = roll_damage(weapon, bonus)
        print(message)
    elif choice == "3":
        current_level = int(input("Enter current level: "))
        default_xp = input("Use default XP gain (50)? (Y/N): ")
        if default_xp.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print("Level up! You are now level", new_level)
        else:
            print("Not enough XP to level up. Still level", current_level)

    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False