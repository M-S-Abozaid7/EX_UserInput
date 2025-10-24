# Boolean 

# [1] In Programming You Need To Known Yuor If Your Code output Is True Or False 
# [2] Boolean Values Are The Two Constant Objects False + True 

# examples 

'''

name = ""

print(name.isspace())              # False

x = " "

print(x.isspace())               # True

'''


'''


print(120 < 200 )          # True
print(540 > 320 )          #True
print(210 < 250)           #True 

'''


'''

# True Values  كلهم تروو


print(bool("moo"))       # True
print(bool(210))
print(bool(180.320))
print(bool(True))
print(bool([1 , 2 , 23 ]))



# False Values     كلهم فولص 

print(bool(0))          # False 
print(bool(""))
print(bool(''))
print(bool([]))
print(bool({}))
print(bool(()))
print(bool(None))

'''

'''

# Boolean Operators 
# [1] and     للدمج ولازم الشروت تتحقق عشان تطلع تروووو
# [2] or  لو واحده صح بس عادييي هتطلع تروووو 
# [3] not  اعكس 


# Examples 

Age = 28 
Country = "Egypt"
Rank = 12.5 

# print(Age > 20 and Country == "Egypt" and Rank == 12.5 )         # True
# print(Age < 20 and Country == "Mansora" and Rank == 12.04 )      # False

# print(Age > 20 or Country == "Mansora" or Rank == 21 )             # True
# print(Age > 40 or Country == "Mansora" or  Rank == 5 )             # False

print(not Age > 20 )         # False
print(not Age < 20 )          # True 

'''