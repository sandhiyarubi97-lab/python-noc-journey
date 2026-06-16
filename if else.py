pwd_correct = False
if (pwd_correct):
    print("correct password")
    print("have nice day")
else:
    print("invalid paasword")
    print("try again")
print("bye")


num = 40
if num % 10 == 1:
    print(str(num) + " " ,"is divisible")
else:
    print(str(num) + " ","is not divisible")

 # nested if
nums = int(input("enter the number:"))
if nums > 99 and nums < 1000 and nums % 2==0:

    print(str(nums) + " " + "is a three digit no.")
else:
    print(str(nums) + " " + "is not a three digit no.")


a = "sandhiya"
if a[0] == 's' or a[0] == 's':
    print("the name starts with s")
else:
    print("no")