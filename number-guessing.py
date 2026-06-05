import random

num=random.randint(1,100)
tries=0
while True:
    guessed = int(input("Enter a number : "))
    tries+=1
    if guessed==num :
        print(f"Congratulation you have found your number after {tries} tries")
        break
    elif guessed>num:
        print("you need to go lower ")
    elif guessed<num:
        print("you need to go higher")
