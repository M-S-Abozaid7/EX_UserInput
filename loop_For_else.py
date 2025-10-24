# ----------------------
# -- Loop => For  ------
# ----------------------
# For item in iterable _object :
# Do Something With Item
# ----------------------
# Item Is A Var You Create And Call Whenever You Want
# item refer to the current position and will run and visit all item to the end
# iterable_object => Sequence [list , tuples , sets , dict , string  of Characters , Etc .....]
# ------------------------------------------------------------------------------------------------

'''
Numbers = [ 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9]

for number in Numbers :

   #  print(number)

    if number % 2 == 0 :   # زوجي even

        print(f"The Number {number} is Even")

    else:

        print(f"The Number {number} is odd")

else:

    print("The Loop Is Finished ")
'''

'''
# ex2 
MyName = "Mohamed"

for letter in MyName :

    print(f" [ {letter.upper()} ] ")
'''

'''
# ex3

myRange = range(1 , 100)

for number in myRange :

    print(number)
'''

'''
# Dictionary

myskills = {
    "HTML" : "90%",
    "CSS" : "80%",
    "PHP" : "70%",
    "JS" : "60%",
    "Py" : "90%",
}

#print(myskills['PHP'])
#print(myskills.get('PHP'))

for skill in myskills :

    print(f"My Progress In Lang {skill} is : {myskills.get(skill)}")
'''

'''
myclothes = {
    "T-shirt" : "1090",
    "Short" : "74",
    "blosa" : "320",
    "pantes" : "800",
}

for clothe in myclothes :

    print(f" My clothes in Store {clothe} is : {myclothes.get(clothe)}")
'''
