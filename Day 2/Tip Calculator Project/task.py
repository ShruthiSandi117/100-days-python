print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip_as_percent = tip/100
bill_split =bill/people
bill_split_people = bill_split*tip_as_percent
print(bill_split_people)
print(f"Each person should play :{bill_split_people:.2f}")
