# ---------------------------------
# Practical Your Age Full Details
# ----------------------------------


# input Age
'''
Age = float(input("What Is Your Age ? "))


# Get Age In All Times

Months = Age * 12
Weeks = Months * 4
Days = Age * 365
Hours = Days * 24
Minutes = Hours * 60
Seconds = Minutes * 60

print("You Lived For : ")
print(f"{Months:,} Months.")
print(f"{Weeks:,} Weeks.")
print(f"{Days:,} Days.")
print(f"{Hours:,} Hours.")
print(f"{Minutes:,} Minutes.")
print(f"{Seconds:,} Seconds.")

print("Long Life  Ya Rab ")

'''

# Write Note

print('*' * 90)
print("You Can Write The First Letter Or Full Name Of The Time Unit ")
print('*' * 90)

# Collect Age Date

U_Age = input(" Please Enter Your Age : ").strip()
float(U_Age)
# Choose Time Unit Date

Unit = input(" Please Choose Time Unit : Months , Weeks , Days  ,All Of Them : ")

Unit.strip().lower()

# Get Time Units

Months = float(U_Age) * 12
Weeks = Months * 4
Days = float(U_Age) * 365
Hours = Days * 24
Minutes = Hours * 60
Seconds = Minutes * 60

if Unit == "Months" or Unit == "M":
    print("You Chosen The Unit Months ")
    print(f"You Lived for {Months:,} Months.")
elif Unit == "Weeks" or Unit == "W":
    print("You Chosen The Unit Weeks ")
    print(f"You Lived for {Weeks:,} Weeks.")
elif Unit == "Days" or Unit == "D":
    print("You Chosen The Unit Days ")
    print(f"You Lived for {Days:,} Days.")
elif Unit == "Hours" or Unit == "H":
    print("You Chosen The Unit Hours ")
    print(f"You Lived for {Hours:,} Hours.")
elif Unit == "Minutes" or Unit == "Mi":
    print("You Chosen The Unit Minutes ")
    print(f"You Lived for {Minutes:,} Minutes.")
elif Unit == "Seconds" or Unit == "S":
    print("You Chosen The Unit Seconds ")
    print(f"You Lived for {Seconds:,} Seconds.")
elif Unit == "All Of Them" or Unit == "All":
    print("You Chosen All of Them ")
    print(f"You Lived for {Months:,} Months.")
    print(f"You Lived for {Weeks:,} Weeks.")
    print(f"You Lived for {Days:,} Days.")
    print(f"You Lived for {Minutes:,} Minutes.")
    print(f"You Lived for {Seconds:,} Seconds.")
else:
    print(" died ")
