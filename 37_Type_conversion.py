#-----------------
# Type conversion 
#-----------------




# str()        عادي يتحول ل float or int 

M = 12 

print(type(M))        # <class 'int'>
print(type(str(M)))      # <class 'str'>


M = 12.21 

print(type(M))         # <class 'float'>
print(type(str(M)))    # <class 'str'>



'''


# tuple()              ينفع نحول tuple ل كل اللي تحت ده        ( )

c = "mohamed"   # string 
n = [ 1 , 2 , 3 , 4, 5 ]     # list 
b = {"A" , "B" , "C"}         # set 
F = { "A":1 , "B":2}         # Dictionary 


print(tuple(c))
print(tuple(n))
print(tuple(b))
print(tuple(F))

print("*" * 29)


'''


'''

# list()      [ ]


c = "mohamed"   # string 
n = ( 1 , 2 , 3 , 4, 5 )    # tuple 
b = {"A" , "B" , "C"}         # set 
F = { "A":1 , "B":2}         # Dictionary   بياخد Key بس 


print(list(c))
print(list(n))
print(list(b))
print(list(F))


print("*" * 29)

'''

'''
#  set( )       كل الاوتبتس بتتغير عشان دي sett


c = "mohamed"   # string 
n = ( 1 , 2 , 3 , 4, 5 )    # tuple 
b = ["A" , "B" , "C"]         # list
F = { "A":1 , "B":2}         # Dictionary   بياخد Key بس 


print(set(c))
print(set(n))
print(set(b))
print(set(F))


print("*" * 29)

'''


'''

# Dict() 


#n = ( ("A" , 1 ) , ("B" ,  2 ) , ("C" , 3 ) , ("M" , 4 ) )    # tuple    هنا عملنا تابل جوه تابل عشان ينفع تتحول ل قاموس 
# b =[["one",1] ,["two" ,2] , ["three" , 3]]# list      هنا عملنا ليست جوه ليست عشان ينفع تتحول 


#print(dict(n))   #{'A': 1, 'B': 2, 'C': 3, 'M': 4} 
#print(dict(b))    # {'one': 1, 'two': 2, 'three': 3}


print("*" * 29)


'''
