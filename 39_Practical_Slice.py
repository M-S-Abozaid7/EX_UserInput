The_name = input("What Is Your Name ? ")
The_Email = input("What Is Your Email ? ")

The_name.capitalize().split()
The_Email.capitalize().split()


The_User_name = The_Email[:The_Email.index("@")]
The_Website = The_Email[The_Email.index("@") + 1:]

print(f"Hello Mr {The_name} Your Email Is {The_Email}")
print(f"Your User Name Is {The_User_name} \n Your Website Is {The_Website}")


