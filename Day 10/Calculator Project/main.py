import art
print(art.logo)
def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1-n2

def mul(n1, n2):
    return n1*n2

def div(n1,n2):
    return n1/n2

def mod(n1, n2):
    return n1%n2

def calculate():
    dictionary ={}
    dictionary = {"+":add, "-":sub, "*":mul, "/":div, "%":mod}

    NeedToContinue = "True"
    first_num = int(input("PLease enter the first number"))
    while(NeedToContinue):

        op = input("Please enter the operation")
        sec_num = int(input("Please enter the second number"))
        operation = dictionary[op]
        answer = operation(first_num, sec_num)
        print(f"{first_num} {op} {sec_num} = {answer}")


        userinput = input("Do you want to continue with previous value as first value?:[y/n]")
        if userinput == "n":
            NeedToContinue = False
            print("\n" *20)
            calculate()
        else:
            first_num = answer

calculate()


