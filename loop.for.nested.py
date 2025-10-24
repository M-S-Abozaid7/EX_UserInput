#----------------------
#-- loop => for -------
#--- Nested Loop-------
#----------------------


# Dictionary

peoples = {
    "mo" : {
        "HTML" : "90%",
        "CSS" : "70%",
        "js" : "80%"
    },
    "salah" : {
        "HTML" : "80%",
        "CSS" : "50%",
        "js" : "40%"
    },
    "Ali" : {
        "HTML" : "100%",
        "CSS" : "100%",
        "js" : "50%"
    },
}

#print(peoples["mo"])
#print(peoples["salah"])
#print(peoples["Ali"])

#print(peoples["mo"]['CSS']
#print(peoples["salah"]['CSS']
#print(peoples["Ali"]['CSS']

'''
# Way1

for name in peoples:

    print(f"Skills And Progress for {name} is : ")

    for skill in peoples[name]:

        print(f"{skill} => {peoples[name][skill]}")

else:

'''

# way2
# هنا سمينا مان كي و مان فاليو علشان الديكشناري كدا
for main_key, main_value in peoples.items():

    print(f"{main_key} progress is: ")
# هنا بق اطفال المان كي و فاليوو
    for child_key,child_value in main_value.items():

        print(f"-{child_key} => {child_value}")






