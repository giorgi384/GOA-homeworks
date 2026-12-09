fruits=["apple","cherry","kiwi","mango","bannana"]
# newlist=[x for x in fruits if "a" in x]
# print(newlist)

# newlist = [x for x in fruits if x != "apple"]
newlist = [x if x != "bannana" else "orange" for x in fruits]



print(newlist)