try:
    age = int(input("How old are you?"))
except ValueError:
    print("Sorry you have to type the number")
    age = int(input("How old are you?"))
if age > 18:
    print(f"You can drive at age {age}.")
