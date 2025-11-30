# Import logo from art.py
from art import logo

print(logo)

def find_highest_bidder(bidders):
    """Checks the bid amount of all people and returns the winner"""
    highest_bid = 0
    winner = ""

    for bidder in bidders:
        amount = bidders[bidder]
        if amount > highest_bid:
            highest_bid = amount
            winner = bidder

    print(f"The winner is {winner} with a bid of ${highest_bid}")

bidders_list = {}

should_continue = True

while should_continue:
    # Ask user for input about name and the bid amount.
    name = input("Enter your name: ")
    bid_amount = int(input("Enter your bid amount: $"))
    bidders_list[name] = bid_amount

    # Ask if there are any other bidders. If yes clear the screen and run it again.

    # If no print out the winner and the end the code.

    other_bidder = input("Are there any other bidder? yes or no: ").lower()

    if other_bidder == "yes":
        print("\n" * 20)
    elif other_bidder == "no":
        should_continue = False
        find_highest_bidder(bidders_list)
    else: 
        should_continue = False
        find_highest_bidder(bidders_list)
