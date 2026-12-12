
print("================================")
print("       MYSTERY ESCAPE GAME")
print("================================")

print("You are trapped in a mysterious house!")
print("You must escape through two rooms.")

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

# Room 2
if key == True:

    print("\n========== ROOM 2 ==========")
    print("You need a password to escape.")

    print("There is a number on the wall: 1234")

    password = input("Enter the password: ")

    if password == "1234":
        print("\nThe door is open!")
        print("Congratulations! You escaped!")
        print("YOU WIN!")

    else:
        print("\nWrong password!")
        print("GAME OVER!")

else:
    print("\nYou couldn't find the key!")
    print("GAME OVER!")
