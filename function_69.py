#-------------------------
#---built in Function-----
#-------------------------
# all()    تستخدم للتحقق مما اذا كان جميع العناصر في الكاىن قابل للتكرار   و لازم كله ترو علشان يعطي ترو لو واحده بس غلط يبقي فولص
# any()     عكس اللي فوق
# bin()    الرقم ب الباينري 
# id()   
#-------------------------


'''
# all()

ex:

x = [1 ,2 ,3,4]
# كدا ترو علشان مفيش صفرر
if all(x):

    print("All elements is true")

else:
    print("Theres At least one element is false")

    
ex:

numbers = [1, 2, 3, 4]
print(all(numbers))  # True لأن جميع الأرقام ليست صفرًا.

values = [0, 1, 2]
print(all(values))  # False لأن 0 يقيّم إلى False.


'''

'''
# any()
# تعطي ترو اذا كان اي عنصر يعطي ترو 
# تعطي فولص اذا كانت جميع العناصر تعطي فولص

#ex: 

values = [0, False, None, 5]
print(any(values))  # True لأن الرقم 5 يقيّم إلى True.

values = [0, False, None]
print(any(values))  # False لأن جميع العناصر تُقيّم إلى False.


x = [0, False,None]

if any(x):

    print("anser t")

else:
    print("anser false")

# anser false

'''

'''

# bin() 
# بترجع ليا الرقم باينري 


print(bin(100))        # 0b1100100
print(bin(2340))      # 0b100100100100

'''

'''
# id()

a = 1 
b = 2 

print(id(1))            # 140706626462632
print(id(2))            # 140706626462664


'''

#-----------------------
#----built in function--
#-----------------------
# sum() جمع 
# round() بتقرب الرقم 
# range()
# print()
#-------------------------

'''
# sum(iterable , start)

a = [1 ,10,19,40]
print(sum(a))     # 70
print(sum(a, 32))   # 102

'''

'''
# round(number, numofdigits)
print(round(150.501))  # 151
print(round(150.501,2 ))   # 150.5

'''

'''
# range(start, end , step)
# استارت م لازم يتكتب ..... الايند لازم يتكتب ..... 

print(list(range(0)))       # []
# هنا انت محدتش البدايه ف عادي هو اعتبر الصفر ده ل الايند ف علشان كدا طبع فاضيه
print(list(range(10)))      #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# هنا البدايه صفر علطول بس النهايه 10 وهو بيقف قبلها ب واحد 
print(list(range(0 , 20 , 2)))   # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
# هنا بق البدايه صفر و النهايه 20 و المسافه بين الرقم و الرقم اتنين 

'''
#print("Hello | mo | salah ")  # هنا لازم تمشي عل كل واحده
#print("hello", "mo", "salah" , sep=" | ")  # هنا استب بيخليها تعمل بسهوله و مره واحده
 

'''
# abs()   القيمه المطلقه 

print(abs(100))
print(abs(-100))
print(abs(10.10))
print(abs(-10.20))

'''

'''
# pow() => power 

print(pow(2, 5))   #  2*2*2*2*2 = 32
print(pow(2 , 5 , 10))  #  2*2*2*2*2 = 32 % 10 = 2 

'''

'''
# min() smallest

# main(item , item ,....)

print(min(1 , 50 , -54 , 30 , 5))  # -54
print(min("A", "S", "X", "mo"))  # A 

# max()  largest
print(max(1 , 50 , -54 , 30 , 5))  # 50
print(max("A", "S", "X", "mo"))  # mo

'''

'''
# slice()

a = ["a", "b" , "c" , "d " , "e", "f"]

print(a[:4])      # ['a', 'b', 'c', 'd ']
print(a[slice(5)])   # ['a', 'b', 'c', 'd ', 'e']

'''
