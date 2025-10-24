#------------------------------------------
# if_elif_else_Nested if_Ternary_condition
#------------------------------------------

# Example of (if_elif_else)
'''

UMane = input("Please Inter You Name : ")
UCountry = input("Please Inter You Country :  ")
UName_Course = "Python Course "
C_Price = 100


if UCountry == "Egypt":

    print(f"Hello Mr/S {UMane} Because You Are From {UCountry}")
    print(f"The Course \"{UName_Course}\" Price IS : ${C_Price - 80}")

elif UCountry == "KSA":
    print(f"Hello {UMane} Because You Are From {UCountry}")
    print(f"The Course \"{UName_Course}\" Price IS : ${C_Price - 35}")

elif UCountry == "Dubai":
    print(f"Hello {UMane} Because You Are From {UCountry}")
    print(f"The Course \"{UName_Course}\" Price IS : ${C_Price - 40}")

else:
    print(f"Hello {UMane} Because You Are From {UCountry}")
    print(f"The Course \"{UName_Course}\" Price IS : ${C_Price - 30}")
'''
# _Ternary_condition

# Condition if true | is condition | else | Condition if false

# ex

Age = 25
Movie = 20

print("Movie Is Not Good 4U "if Age < Movie else "Movie Is Good 4U ")

