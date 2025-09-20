# Python Dice Roll Assignment

import random

# Main Roll Dice Function
def roll2Dice():
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    sum = die1 + die2
    print(f"{die1},{die2} (sum: {sum})")

    return sum

# Main Program Loop 
loop = True
while loop:
  # Print Main Menu
  print("\nMAIN MENU")
  print("1: Roll Dice Once")
  print("2: Roll Dice 5 Times")
  print("3: Roll Dice 'n' Times")
  print("4: Roll Dice until Snake Eyes")
  print("5: EXIT")

  # Get Menu Selection from User
  selection = input("Enter Selection (1-5): ")

  # Take Action Based on Menu Selection  
  if selection == "1":

    print("\nRoll Dice Once")
    roll2Dice()

  elif selection == "2":

    print("\nRoll Dice 5 Times")

    n = 0
    while n < 5:
      roll2Dice()
      n = n + 1
  elif selection == "3":

    print("\nRoll Dice 'n' Times")

    amount = int(input("How many rolls would you like? "))

    n = 0
    while n < amount:
      roll2Dice()
      n = n + 1
  elif selection == "4":
    print("\nRoll Dice until Snake Eyes")

    n = True
    i = 0
    while n:
      total = roll2Dice()
      i = i + 1
      if total == 2:
        print(f"SNAKE EYES! It took {i} rolls to get snake eyes.")
        n = False
        break

  elif selection == "5":
    print("EXIT")
    loop = False
  else: 
    print("Selection does not exist!")