from game import play_dice

def menu():
    while True:
        print("1. Roll Dice")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            play_dice()
        elif choice == "2":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()