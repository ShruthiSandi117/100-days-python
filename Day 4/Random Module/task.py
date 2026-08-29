import random
head = "head"
tail = "tail"
randNumber = random.randint(1, 100)
print(randNumber)
if randNumber >50:
    print(f"{head}")
else:
    print(f"{tail}")