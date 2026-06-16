import random
num = random.randint(1 , 20)
guess = int(input("can you guess the number am thinking ? it is below 20 :"))
while num != guess:
    if guess > num:
        print("you are thinking higher")
    else:
        print("you are thinking lower")
    guess = int(input("guess again:"))
print("you won!")