import random

while True:
    input("Press Enter to roll the dice or type 'exit' to quit: ")
    if input().lower() == 'exit':
        break
    dice_roll1 = random.randint(1, 6)
    dice_roll2 = random.randint(1, 6)
    print(f"You rolled a {dice_roll1}, {dice_roll2}!")
