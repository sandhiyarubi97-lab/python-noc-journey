name = input("what is your name:")
print("hello" + " ",name)
height = float(input("what is your height:"))
height_inches="{:.2f}".format(height/2.54)    #string.format so use " " {syntax type}
print(type(height))
print("you are " , str(height) , "cm")
print("you are" , height_inches ,"cm")
#print("you are" , str(height/2.54) , " " ,"inches tall")
