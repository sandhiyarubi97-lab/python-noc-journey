snacks = ["cake", "cookies", "candies"]
snacks[2] = "drinks"
print(snacks)

fruits = ["apple", "banana", "carrot", "pomegranate"]
print(fruits)
print(fruits[0])
print(fruits[3])
fruits[1] = "guava"   #change the items
print(fruits)
snacks.append("munch")               # adding items at the end of the list:
print(snacks)
snacks.insert(1, "crackers")       # adding items athe middle of the list
print(snacks)
fruits.extend(snacks)                 # combine/extend 2 lists
fruits.remove("apple")
fruits.pop()
print(fruits.index("guava"))

print(fruits)