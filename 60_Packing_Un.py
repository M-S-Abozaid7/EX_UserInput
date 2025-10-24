#---------------------------------------------------
#--Function Packing , Unpacking Arguments **KWargs--
#---------------------------------------------------


#-----------------------------------------------------
# -- Function Packing    =>> list
# النجمه دي علشان ميحددش ليك عدد معين من الادخال كدا هو مفتوح لاي عدد
#-----------------------------------------------------

'''
ex:

def Full_name(*limit):

    first_name= input("Please Enter Your First Name : ")

    Middle_name = input("Please Enter Your Middle Name : ")

    last_name = input("Please Enter Your First Name : ")


    print(f"Hello {first_name.strip().capitalize()} {Middle_name.strip().capitalize()} {last_name.strip().capitalize()}")

Full_name('limit')



'''

'''
EX:

def show_Details(*skills):

    Namesa =input("please Enter Your Name : ")


    print(f"Hello {Namesa} Your skills is : ")

    for skill in skills:

        print(skill)

show_Details("HTML", "- CSS", "- PYTHON", "- MySQL", "- C#", "- C++")

'''


#-----------------------------------------------------
# -- Function UnPacking **Arges     =>> Dict
# النجمه دي علشان ميحددش ليك عدد معين من الادخال كدا هو مفتوح لاي عدد
#-----------------------------------------------------

'''
def show_skills(**skills):

    print(type(skills))

    for skill, value in skills.items():

        print(f"{skill} =>> {value}")


show_skills(html="80%", CSS="34%", JS="90%")

'''

'''
My_skills = {
    'HTMl' : "89%",
    'CSS' : "78%",
    'JS' : "43%",
    'Py' : "093%",
}


def show_skills(**skills):

    print(type(skills))

    for skill, value in skills.items():

        print(f"{skill} =>> {value}")


show_skills(**My_skills)

'''


#--------------------------------------
#----------------TRANING---------------
#--------------------------------------


my_Tuple = ("HTML","CSS","JS","PHP")

my_skills = {
    "PYTHON" : "89%",
    "MySQl" : "90%",
    "Dart"  : "70%",
    "Go" : "98%",
}

def show_skills(*skills , **skillswithprogres):

    Names = input("please Enter Your name : ")

    print(f"Hello {Names} \n skills without Progress is : ")

    for skill in skills:

        print(f"- {skill}")

    print("Skills with progress is : ")

    for skill_key, skill_value in skillswithprogres.items():

        print(f"- {skill_key} =>> {skill_value}")

show_skills(*my_Tuple, **my_skills)

