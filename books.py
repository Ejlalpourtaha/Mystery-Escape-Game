
# Display the game title
def show_title():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")


# Room 1
def room_one():
    print("\n========== ROOM 1 ==========")
    print("1. Table")
    print("2. Closet")
    print("3. Chest")

    choice = input("Choose an object: ")

    if choice == "1":
        print("You found a key!")
        return True

    elif choice == "2":
        print("The closet is empty!")
        return False

    elif choice == "3":
        print("The chest is locked!")
        return False

    else:
        print("Invalid choice!")
        return False


# Hint system
def give_hint():
    print("\nHINT: Look under the table!")


# Room 2
def room_two():
    print("\n========== ROOM 2 ==========")
    print("Find the password to escape.")
    print("Hint: The password is 1234")

    password = input("Enter the password: ")

    if password == "1234":
        print("\nThe door is open!")
        print("Congratulations! YOU WIN!")
    else:
        print("\nWrong password!")
        print("GAME OVER!")


# Main game
def main():
    show_title()

    print("\nYou are trapped in a mysterious house!")
    print("Find the key to escape.")

    key = room_one()

    if key == False:
        hint = input("\nDo you need a hint? (yes/no): ")

        if hint.lower() == "yes":
            give_hint()
            key = room_one()

    if key == True:
        room_two()
    else:
        print("\nYou couldn't find the key!")
        print("GAME OVER!")


main()
