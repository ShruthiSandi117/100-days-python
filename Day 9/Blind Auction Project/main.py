import art
print(art.logo)
# TODO-4: Compare bids in dictionary
def finding_highest_bidder(BidDictionary):
    max =0
    winner=""
    for key, value in BidDictionary.items():
        if value > max:
            max = value
            winner = key
    print(f"Winner is {winner} and bidding amount is {max}")


# TODO-1: Ask the user for input
Play_to_be_continued = True
BidDict = {}
while(Play_to_be_continued):
    name = input("PLease enter your name:")
    price = int(input("Please enter your price"))
# TODO-2: Save data into dictionary {name: price}
    BidDict[name]=price
# TODO-3: Whether if new bids need to be added
    ask = input("Whehter if new bids need to be added [y/n]?")
    if ask == 'n':
        Play_to_be_continued =False
        finding_highest_bidder(BidDict)
    else:
        print("\n" * 20)





