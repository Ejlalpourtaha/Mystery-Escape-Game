
print("================================")
print("       MYSTERY ESCAPE GAME")
print("================================")

print("You are trapped in a mysterious house!")
print("You must escape through two rooms.")

# Inventory System
inventory = []


def add_item(item):
    if item not in inventory:
        inventory.append(item)
        print(f"{item} added to your inventory!")


def show_inventory():
    print("\n========== INVENTORY ==========")

    if len(inventory) == 0:
        print("Your inventory is empty!")

    else:
        for item in inventory:
            print("-", item)

    print("===============================")


# Room 1
print("\n========== ROOM 1 ==========")
print("There are three objects in the room:")
print("1. Table")
print("2. Closet")
print("3. Chest")

choice = input("What do you want to check? ")

key = False

if choice == "1":
    print("You found a key under the table!")
    key = True
    add_item("Key")

elif choice == "2":
    print("The closet is empty!")

elif choice == "3":
    print("The chest is locked!")

else:
    print("Invalid choice!")

# Hint System
if key == False:
    hint = input("\nEnter H for a hint: ")

    if hint.lower() == "h":
        print("Hint: Look under the table!")

        choice = input("Try again: ")

        if choice == "1":
            print("Great! You found the key!")
            key = True
            add_item("Key")

# Inventory Menu
if key == True:

    show_choice = input(
        "\nDo you want to view your inventory? (y/n): "
    )

    if show_choice.lower() == "y":
        show_inventory()

# Room 2
if key == True:

    print("\n========== ROOM 2 ==========")
    print("You need a password to escape.")

    print("There is a number on the wall: 1234")

    password = input("Enter the password: ")

    if password == "1234":
        print("\nThe door is open!")
        print("You escaped the room!")
        print("YOU WIN!")

    else:
        print("\nWrong password!")
        print("GAME OVER!")

else:
    print("\nYou couldn't find the key!")
    print("GAME OVER!")
