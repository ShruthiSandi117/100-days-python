#TODO: Create a letter using starting_letter.txt
PLACEHOLDER_NAME = "[name]"
#for each name in invited_names.txt
names =[]
with open("../Mail Merge Project Start/Input/Names/invited_names.txt", "r") as namefile:
    list_of_names = namefile.readlines()

#Replace the [name] placeholder with the actual name.
with open("../Mail Merge Project Start/Input/Letters/starting_letter.txt", "r") as letterfile:
    letter_content = letterfile.read()
    for name in list_of_names:
        stripped_name = name.strip()
        new_letter = letter_content.replace(PLACEHOLDER_NAME, stripped_name)
        print(new_letter)

#Save the letters in the folder "ReadyToSend".
        with open(f"../Mail Merge Project Start/output/ReadyToSend/letter_for_{stripped_name}.txt", "w") as outputfile:
            outputfile.write(new_letter)

#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp