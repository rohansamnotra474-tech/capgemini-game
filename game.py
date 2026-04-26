import random

def play_dice():
    print("\n--- Dice Roll Game ---")

    user_roll = random.randint(1, 6)
    comp_roll = random.randint(1, 6)

    print(f"You rolled: {user_roll}")
    print(f"Computer rolled: {comp_roll}")

    if user_roll > comp_roll:
        print("Result: You Win 🎉")
    elif user_roll < comp_roll:
        print("Result: Computer Wins 💻")
    else:
        print("Result: It's a Tie 🤝")