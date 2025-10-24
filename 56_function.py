#-------------------------
#--Function And Return----
#-------------------------
#[1] A Function is A Reusable Block Of Code Do Task
#[2] A Finction Run When You Call It
#[3] A Fuction Accept Element To Deal With Called [Parameters]
#[4] A Function Can Do The Task Without Returning Data
#[5] A Function Can Return Data After Job Is Finished
#[6] A function Create To Prevent DRY
#[7] A function Accept Elements When You Call it Called [Arguments]
#[8] there's A Bulit-in Functions And User Defined Functions
#[9] A Function is For All Team And All Apps
#------------------------------------------------------



'''

EX1

# daf      =>> Function Keyword [Degine]
# say_hello()     =>>    Function Name
# Name     =>>    Parameter
# print(f"Hello {name}")      =>>>>   Task
# say_hello("Ahmed")      =>>>>>>>   Ahmed Is the Argument


def say_hello(name):

    print(f"hello {name}")

say_hello("MOhamed")

'''

'''
Ex2

def operation(A,B):

    print(A + B )
    print(A - B )
    print(A * B)
    print(A ** B)

operation(5, 3 )     # 8 / 2 / 15/ 125
operation(4, 2 )     # 6 / 2 / 8 / 16

'''

'''
Ex3

def operation(n1, n2 ):
# هنا عملنا شرط ان لو n1,n2 مش int اطبع له ان لازم يكونوا int غير ذلك اعمل العمليه
    if type(n1) != int or type(n2) != int:

        print("Only Integers Allowed")

    else:

        print(n1 + n2)

operation("mo", 133)      # Only Integers Allowed
operation(43, 23)         # 66


'''

'''
Ex4

def Full_name(First, Middle, Last):

    print(f"Hello {First.strip().capitalize()} {Middle.strip().capitalize()} {Last.strip().capitalize()}")

Full_name("MohameD ", "SaLah " , "ABOzaid")

'''




#-------------------------------------
#----Function Default Parameters-------
# هن الاخر بتحط افتراض عشان لو اليوزر مدخلش حاجه ده يدخل مكانه
#-------------------------------------


'''
EX: 

def say_hello(name="Unknown", age="Unknown", ciuntry="Unknown"):

    print(f" Hello {name} Your Age Is {age}  \n Your Country is {ciuntry}")

say_hello("Mo", 23 , "Cairo")    #  Hello Mo Your Age Is 23  Your Country is Cairo
say_hello("Ali" , 32)           # Hello Ali Your Age Is 32  Your Country is Unknown
say_hello()                    #  Hello Unknown Your Age Is Unknown  Your Country is Unknown

'''




#----------------------
#----Function Scope----
#----------------------

#   حوار جاوبل ده لو عايز تغير فاريابل جوه الفانكشن لازم تكتب جلوبل و القيمه الجديده

'''
x = 1    # Global Scope

def one():

    x = 2
# هنا x القيمه م جوه الفانكشن ولو مش موجوده بتطلع تاخد القيمه اللي بره
    print(f"print var from function scope {x}")

def two():

    global x

    x = 4

    x = 90
# هنا x القيمه م جوه الفانكشن ولو مش موجوده بتطلع تاخد القيمه اللي بره

    print(f"print var from function scope {x}")


print(f"print var from Global Scope {x}")
# هنا بق بياخدها من بره لانه مش ف فانكشن اصلاااا
one()
two()

'''

#----------------------------------
#------Function ==>>> lambda-------
#----------------------------------
# [1] it has no name
# [2] You van Call it inline without Defining it
# [3] You Can Use It in Return Data Form Another Function
# [4] Lambda Used For Simple functions And Def Handle The Large Tasks
# [5] Lambda is one single Expression not Block of code
# [6] Lambda Type is Function
#-------------------------------------------------------------------------------


'''
def say_hello(name) : return f"hello {name}"

hello = lambda name : f"hello to {name}"


print(say_hello("AAPNCe"))
print(say_hello("ahmed"))

'''


