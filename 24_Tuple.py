# Tuple()

# [1] Tuple items Are Enclosed in parentheses ( )
# [2] you can remove the parentheses if you can 
# [3] Tuple are ordered , To use Index to Access Items 
# [4] Tuple Are Immutable => you cant Add or Delete 
# [5] Tuple Items Is Not Unique 
# [6] Tuple can Have Different Data Types 
# [7] Operators Used in strings and lists available In Tuple 


# Tuple syntax & Tuple Test 

#my_as = ( " mohamed " , " ali " , " mostafa ")
#My_zx =  " mohamed " , " ali " , " mostafa "

#print(my_as)         # (' mohamed ', ' ali ', ' mostafa ')
#print(My_zx)         # (' mohamed ', ' ali ', ' mostafa ')

# Tuple Indexing 

#My_ed = ( 12 , 21 , 0 , 8 , 87 )

#print(My_ed[0])          # 12
#print(My_ed[-1])         # 87 
#print(My_ed[-3])          # 0 

#cv_e = ( 5 , 65 , 87 , 95 )

#print(cv_e[0])         # 5
#print(cv_e[-1])       # 95 

# Tuple Assign Values  مينفعش نعدل فيها اول نضيف ليها حاجه 

# Ny_some = ( 12 , 54 , 84 , 99 )
# Ny_some[1] = "twe"
#print(Ny_some)        # 'tuple' object does not support item assignment
 

# Tuple Items         # يمكن تكرار العناصر براحتنا عادي و ممكن نحط داتا مختلفه عادي مع بعض 

# My_thing = ( "mo" , 12 , 21.01 , "mo" , False)
# print(My_thing[0])        # mo
# print(My_thing[-1])       # False 

# Tuple with one element 

# myTuple1 = ("mohamed",)
# myTuple2 = "mohamed",

# print(myTuple1)      # ('mohamed')
# print(myTuple2)      # ('mohamed')

# print(type(myTuple1))    # Tuple
# print(type(myTuple2))    # Tuple 


# Tuple Concatenation 

#a = ( 1 , 23 , 54 , 87 )
#b = ( 55 , 78 , 98 )
#c = ( "A" , "BV" , True)

#D = a + b + c 

#print(D)


# Tuple , List , String Repeat (*)

#Mystr = "salah"
#Mylis = [ 12 , 54 ]
#MyTuple = ("a" , "m")

#print(Mystr * 10 )        # salahsalahsalahsalahsalahsalahsalahsalahsalahsalah 
#print(Mylis * 10 )        # [12, 54, 12, 54, 12, 54, 12, 54, 12, 54, 12, 54, 12, 54, 12, 54, 12, 54, 12, 54]
#print(MyTuple * 10 )     # ('a', 'm', 'a', 'm', 'a', 'm', 'a', 'm', 'a', 'm', 'a', 'm', 'a', 'm', 'a', 'm', 'a', 'm', 'a', 'm')



# Metods => count( )

# My_BMW = (12 , 12 , 54 , 87 , 21 )
# print(My_BMW.count(12))   # 2
# print(My_BMW.count(54))   # 1 
# print(My_BMW.count(99))   # 0 


# Methods => index()

# p = ( 1, 2 , 3 , 8 , 7 , 9 )
# print(p.index(3)) # 2

# print(f"The position of Index Is : {p.index(3)}")          # The position od Index Is : 2 
# print(" The position of Index Is : {:d} ".format(p.index(3)))  #  The position of Index Is : 2 

# Tuple Destruct 

#A = ("a" , "B" , "s")
#x , y, z = A
#print(x)  # a 
#print(y)  # B 
#print(z)   # s 


#A = ("a" , "B" , 5 , "s")
#x , y, z = A

#print(x)
#print(y)      
#print(z) 
# هنا ف ايرور لان عدد المدخلات لا يساوي المخرجات 

#A = ("a" , "B" , 5 , "s")
#x , y, _,  z = A

#print(x)    # a
#print(y)       # B 
#print(z)      # s 
# هنا انا همشت ال 5 عشان انا حطيت اندر اسكور 

for i in range(1, 13):
    print(i * 3)
