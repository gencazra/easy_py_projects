# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

bids = {}  

while True: 
    print("Welcome to the secret auction program.")
    name = input("\nWhat is your name? ")
    bid = int(input("What is your bid? $"))  

    bids[name] = bid  

    question = input("\nAre there any other bidders in the room? Type 'yes' or 'no': ").lower()
    if question == "no":
        break
    else : 
        print("\n" * 100)  


highest_bid = 0
winner = ""

for bidder in bids:
    if bids[bidder] > highest_bid:
        highest_bid = bids[bidder]
        winner = bidder

print(f"\nThe winner is {winner} with a bid of ${highest_bid}!")
