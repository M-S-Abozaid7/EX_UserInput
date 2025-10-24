# Regular Expressions 
# 

import re 

'''

#my_search = re.search("[A-Z]", "MohamEdsAlah")

#print(my_search)
#print(my_search.span())
#print(my_search.group())

#print("*" * 20)

#is_email = re.search(r"[A-z0-9\.]+@[A-z0-9]+\.(com|net)","mo@hamed.com")


#if is_email:

#    print("This is a vslid email")

#    print(is_email.span())
#    print(is_email.string)
#print(is_email.group())


#else:

#    print("This is a vslid email")

#print("*" * 20)


email_input = input("Please Write Your Email : ")

search = re.findall(r"[A-z0-9\.]+@[A-z0-9]+\.(com|net)", email_input)


empty_list = []

if search != [] :

    empty_list.append(search)

    print("email added ")

else:

    print("Invalid Email")

for email in empty_list:

    print(email)
'''


string_one = "I Love Python"

search_one = re.split(r"\s" , string_one, 1)

print(search_one)

print("*" * 30)

string_two = "How-To_Write_A_Very-Good-Article"

search_two = re.split(r"-_", string_two)

print(search_two)

print("*" * 30)

for word in enumerate(search_two,1):

    print(word)