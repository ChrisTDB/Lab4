"""
Author: Christopher Orta
Date: 2025-09-15
Purpose: Deals user inputted number of cards from a standard deck.
"""

import random

nums = ['A','2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
suits = ['c', 'h', 's', 'd']
deck = [num + suit for num in nums for suit in suits]

while True:
    howmanycards = input("How many cards would you like to be dealt? Type 'exit' to quit: ")
    if howmanycards.lower() == 'exit':
        print("Exiting the card dealer. Goodbye!")
        break
    elif not howmanycards.isdigit():
        print("Please enter a valid number.")
        continue
    howmanycards = int(howmanycards)
    for i in range(howmanycards):
        card = random.choice(deck)
        print(card)
