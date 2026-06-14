import random

def roll_dice():
    return random.randint(1, 6)

print("🎲 Dice Roller")
while True:
    result = roll_dice()
    print(f"You rolled: {result}")
    
    again = input("Roll again? (y/n): ")
    if again.lower() != "y":
        break