# List Contains Admins
Admins = ["Mohamed", "Mahmod", "Ali", "Selim", "Aya", "Asmaa"]

# Login
Name = input("Please Enter Your Name : ").strip().capitalize()

# If Name Is In Admins

if Name in Admins:

    print(f"Hello {Name} Welcome Back ")

    option = input("Delete Or Update Your Name ? ").strip().capitalize()

    # Update Option
    if option == 'Update' or option == 'U':
        theNewName = input("Your New  Name Please ").strip().capitalize()

        Admins[Admins.index(Name)] = theNewName

        print(f" Your New Is Update \n {Admins} ")

    # Delete Option
    elif option == 'Delete' or option == 'D':

        Admins.remove(Name)

        print(f" Your New Is Delete \n {Admins} ")
    else:

        print("You Write Wrong ")
else:

    Status = input("Not Admin , Add You Y or N ? ").strip().capitalize()

    if Status == "Yes" or Status == 'Y':

        print("You Have Been Added ")

        Admins.append(Name)

        print(Admins)

    else:

        print("You Are Not Added ")
