programming_dictionary = {"Bug": "An error in a program that prevents the program from running as expected.", "Function": "A piece of code that you can easily call over and over again."}
print(programming_dictionary["Bug"])


programming_dictionary["new"] = "Hello this is dictionary"
print(programming_dictionary["new"])

for key in programming_dictionary:
    print(programming_dictionary[key])