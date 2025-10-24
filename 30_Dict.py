# Dictionary 
# [1] Dict Items Are Enclosed in Curly Braces {}
# [2] Dict iTEMS Are Contains Key : Value 
# [3] Dict Key Need to Be Immutable => (Number , String , Tuple ) Lists and Allowed   مينفعش نعملها list 
# [4] Dict Value can have any Data Types 
# [5] Dict Key Need To Be Unique    لازم يكون الحاجه واحده بس لان بياخد بالجديد 
# [6] Dict Is Not Orderd You Access Its Element With Key 

# Dict 
'''

# User = {  
    "name" : "salah",
    "Age" : 18 ,
    "country" : "Qebab",
    "skills" : ["HTML" , "CSS" , "JS"] ,
    "rating" : 20
}

print(User)                     # {'name': 'salah', 'Age': 18, 'country': 'Qebab', 'skills': ['HTML', 'CSS', 'JS'], 'rating': 20}
print(User['Age'])              # 18 
print(User.get("Age"))          # 18

# Two-Dimensional Dictionary 

Dict_ex = {
     "One" : {
        "name" : "Ahmed",
        "Age" : 18 ,
        "Skill" : "HTML"
    },
    "Two" : {
        "name" : "mo",
        "Age" : 13,
        "Skill" : "CSS"
    },
    "Three" : {
        "name" : "Ali",
        "Age" : 180 ,
        "Skill" : "JS"
    }
}

print(Dict_ex)                                # {'One': {'name': 'Ahmed', 'Age': 18, 'Skill': 'HTML'}, 'Two': {'name': 'mo', 'Age': 13, 'Skill': 'CSS'}, 'Three': {'name': 'Ali', 'Age': 180, 'Skill': 'JS'}}
print(Dict_ex['One'])                         # {'name': 'Ahmed', 'Age': 18, 'Skill': 'HTML'}
print(Dict_ex['One']['name'])                 # Ahmed

print(Dict_ex["Two"])                         # {'name': 'mo', 'Age': 13, 'Skill': 'CSS'}
print(Dict_ex["Two"]["name"])                 # mo
         
print(Dict_ex["Three"])                       #{'name': 'Ali', 'Age': 180, 'Skill': 'JS'}
print(Dict_ex["Three"]["name"])               # Ali


# Dictionary Length 

print(len(Dict_ex))                            # 3 
print(len(Dict_ex["Three"]))                   # 3


'''

'''

# create Dictionary From Variables 


Dict_ex1 = {
        "name" : "Ahmed",
        "Age" : 18 ,
        "Skill" : "HTML"   
}
Dict_ex2 = {
        "name" : "mo",
        "Age" : 13,
        "Skill" : "CSS" 
}
Dict_ex3 = {
        "name" : "Ali",
        "Age" : 180 ,
        "Skill" : "JS"   
}

AllDict_ex = {
       "one" : Dict_ex1,
       "Two" : Dict_ex2,
       "three" : Dict_ex3
}

print(AllDict_ex)          #{'one': {'name': 'Ahmed', 'Age': 18, 'Skill': 'HTML'}, 'Two': {'name': 'mo', 'Age': 13, 'Skill': 'CSS'}, 'three': {'name': 'Ali', 'Age': 180, 'Skill': 'JS'}}
print(AllDict_ex["one"])    # {'name': 'Ahmed', 'Age': 18, 'Skill': 'HTML'}
print(AllDict_ex["one"]["Age"])   # 18

print(AllDict_ex["Two"])        # {'name': 'mo', 'Age': 13, 'Skill': 'CSS'}
print(AllDict_ex["Two"]["Age"])  # 13

print(AllDict_ex["three"])       # {'name': 'Ali', 'Age': 180, 'Skill': 'JS'}
print(AllDict_ex["three"]["Age"])      # 180

'''

'''
# Dictionary Methods 

# Clear ( ) 

User = { 
    "name" : "Ahmed"
}

print(User)       # {'name': 'Ahmed'}

User.clear()
print(User)         # {}

'''

'''
# Update ( )

ex_2 = {
    "name" : "ali"
}
ex_2.update({"country" : "Egypt", "skil" : "JS"})
print(ex_2)
'''

'''
# copy( ) 

x = {
    "Age" : 15 
}

b = x.copy()
print(b)

x.update({"name" : "ali" , "country" : "Egypt"})
print(x)         # {'Age': 15, 'name': 'ali', 'country': 'Egypt'}
print(b)         # {'Age': 15} 

'''

'''
# Keys () + values()

x = {
    "Age" : 15 
}

print(x.keys())         # dict_keys(['Age'])
print(x.values())       # dict_values([15])

'''
'''
# setdefault()

ser = {
    "name" : "ahmed"
}

print(ser)           #{'name': 'ahmed'}
print(ser.setdefault("name","amr"))     # ahmed     هنا هو دول عل النيم لقي ف نيم ف دخل جاب الاسم اللي ف القاموس 
print(ser.setdefault("age" , 25))        # 25   
print(ser)                     # {'name': 'ahmed', 'age': 25}

'''

'''
# popitem()

ser = {
    "name" : "ahmed",
    "age" : 15
}

print(ser)             # {'name': 'ahmed', 'age': 15}
ser.update({"country" : "Egypt"})
print(ser.popitem())   # ('country', 'Egypt')

'''

'''
# item()      بيطلع كله حتي لو عدلت فيه 


ser = {
    "name" : "ahmed",
    "age" : 15
}

allItems = ser.items()       
print(ser)                       # {'name': 'ahmed', 'age': 15}
ser.update({"country" : "Qubab"})
print(allItems)                   # dict_items([('name', 'ahmed'), ('age', 15), ('country', 'Qubab')])

'''

'''
# fromkeys ()      #  من الاخر بيعمل ليك قامووس

X = ('masora' , 'Qedad' , 'marsa')
B = "w"
Y = (12 , 21 , 58 )
H = ('ali' , 'ahmed' , 'mo' )

print(dict.fromkeys(X , B ))        # {'masora': 'w', 'Qedad': 'w', 'marsa': 'w'}
print(dict.fromkeys(Y , B ))        # {12: 'w', 21: 'w', 58: 'w'}
print(dict.fromkeys(H , B ))        # {'ali': 'w', 'ahmed': 'w', 'mo': 'w'}
print(dict.fromkeys(B , X ))        #{'w': ('masora', 'Qedad', 'marsa')}

'''