#----------------
# Loop => While -
#----------------
# While Condition_IS_True
# Code Will Run

'''
# Ex1
A = 7

while A < 21:
    print(A)

    A += 1  # A = A +1
'''

'''
# Ex2

Name_f = ["Mo" , "Salah" , "Ali" , "Aya" , "Asmaa" , "Valverde" , "CR7"]

a = 0

while a < len(Name_f):

    print(f"#{str(a + 1).zfill(2)} {Name_f[a]}")

    a += 1

else:

    print("All fri Are Printed ")
'''

'''
# Ex3

My_tem = ["Luin" , "Car2" , "mi3" , "Toni22" , "men23" , "Fal8" , "Bile5" , "Kama6" , "Vini7" , "Mb9" , "Rod11"]

Player = 0

while Player < len(My_tem):

    print(f"*{str(Player + 1 ).zfill(2)} {My_tem[Player]}")

    Player += 1

else:
    print("All Player Are Very Good ")
'''


'''
# Ex4

# Empty List To Fill Later
My_Fav_Webs = []

# Maximum Allowed Web
Max_webs = 5

while Max_webs > 0 :

    # Input The New Website
    web = input("Website Name Without https:// ")

    # Add the New Website To The List
    My_Fav_Webs.append(f"https:// {web.strip().lower()}")

    # Decrease One Num From Allowed Web

    Max_webs -= 1

    # print The Add Massege

    print(f"website Added , {Max_webs} places Left ")

    print(My_Fav_Webs)

else:

    print("BookMark is Full , You Cant Add More  ")

# Check if List Is NOt Empty

if len(My_Fav_Webs) > 0 :

    # Sort The List

    My_Fav_Webs.sort()

    index = 0

    print("Printing The List Of  Web In Your BookMark ")

    while index < len(My_Fav_Webs):

        print(My_Fav_Webs[index])

        index += 1

'''


'''
# عدد المحاولات
tries = 5

# الباسورد الصحيحه
MainPassword = "132006"

# الباسورد اللي اليوزر هيدخله

inputPassword = input("Write Your Password : ")

while inputPassword != MainPassword :

    tries -= 1

    print(f" Wrong Password , {'Last' if tries == 0 else tries } Chance Left ")

    inputPassword = input("Write Your Password : ")

    if tries == 0 :

        print("All Tries Is Finished ")

        break
else:

    print("Correct Pasword")

'''


