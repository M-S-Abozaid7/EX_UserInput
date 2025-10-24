# set ()
# [1] Set Items are Enclosed in Curly Braces { }
# [2] Set Items Not Ordered And Not Indexed 
# [3] Set indexing and slicing Cant Be done 
# [4] Set has Only Immutable Data Types (Numbers , Strings , Tuple ) Lists and Dict are not  
# [5] set items is unique 


 # my_ds = { "mhmd" , 1 , 54 , "salah " , "mhmd" , 1 , 54 , (12 , 25 )}
# print(my_ds)    # هنا الاجابه هتكون كتير لانها بتتغير 
# print(my_ds[0:3])  # error 
#   ملخص النقط اللي فوق دي كلها ان السيت بتتحط ف كيرلي براكت و ليست مرتبه و مينفعش نعمل ليها اندكس وبتستقبل ارقام و
#  استرنج و تابل عادي اخر حاجه انها بتاخد الحاجه مره بس مفيش تكرار 



# methods                    المخرجات قابله للتغير لانها مش مرتبه 

# clear()      للايزاله 

# B = {12 , 54 , 65 }
#B.clear()
#print(B)      # set()

# union()    # للدمح 

#A = {"mo" , "salah" , "ali" }
#B = {"one" , "twe" , "three" }
#C = {"asmaa" , "bosy" , "ahmed"}

#print(B | A  | C )            # {'mo', 'salah', 'ali', 'twe', 'one', 'three'}
#print(B.union(A , C ))        # {'mo', 'salah', 'ali', 'twe', 'one', 'three'}

# add()   لايضافه بس عنصر واحد 

#D = { 1 , 2 , 5 , 4 }
#D.add(10)
#D.add(21)
#print(D)         # {1, 2, 4, 5, 10, 21}

# copy()       بيعمل كوبي للاصل بس 

#e = {1 , 2 , 3}
#m =e.copy

#e.add(5)

#print(e)
#print(m)

# remove()     لايزاله 

#g = {1 , 2 , 3 }
#g.remove(1)         # {2 , 3 }
# g.remove(7)        # error
#print(g)

# discard()      للايزاله بس مش بيطلع ايرور 


#f = {1 , 2 , 3 }
#f.discard(1)         # {2 , 3 }
#f.discard(7)        # {2 , 3 }
#print(f)

# pop()           بيطلع كل مره مخرج مختلف علشان هو مش مرتب وكمان مفيش اندكس 

# V = {"A" , True , 12 , 54 }
# print(V.pop())          


# update()

#A = { 1 , 2 , 3 }
#B = { 1 , "one" , "twe" , 2}
#M = {"HTML" , "CSS" , "one"}

#A.update(B)
#A.update(M)
#print(A)

# difference()     هنا بيجيب الفرق بس ف الاخر مش بيتاثر     # -

#A = {1 , 2 , 3 , 4 }
#B = {1 , 2 , "one" , "twe"}
#print(A)          # {1 , 2 , 3 , 4 }
#print(A.difference(B))      # {3, 4}               ###### A - B 
#print(A)                # {1 , 2 , 3 , 4 }

#print("*" * 20 )

# difference_update()      هنا بيجيب الفرق و في الاخر بياثر 

#C = {1 , 2 , 3 , 4 }
#D = {1 , 2 , "one" , "twe"}
#print(C)          # {1 , 2 , 3 , 4 }
#C.difference_update(D)                   
#print(C)                # 

#print("*" * 20 )


# intersection()   العناصر المشتركه       # & 

# e = { 1 , 2 , 3 , 4 , "x"}
#m = {1 , "mo" , "x" , 4 }
#print(e)             # {1, 2, 3, 4, 'x'}
#print(e.intersection(m))            # {1, 'x', 4}
#print(e)              # {1, 2, 3, 4, 'x'}

#print("*" * 40)


# intersection_update()    العناصر المشتركه  بس معمول ليها اب ديت      # & 

#h  = { 1 , 2 , 3 , 4 , "x"}
#v  = {1 , "mo" , "x" , 4 }
#print(h)             # {1, 2, 3, 4, 'x'}
#h.intersection_update(v)           
#print(h)              # {'x', 1, 4}

# symmetric_difference()     بيطلع الحاجات اللي مش موجوده ف الاتنين 

# i = { 1 , 2 , 3 ,  "K"}
# B = {"ali" , 1 , 2 , "K" , "m"}

# print(i)        # {1, 2, 3, 'K'}
#print(i.symmetric_difference(B))       # {'m', 3, 'ali'}
#print(i)           # {1, 2, 3, 'K'}

#print("*" * 21 )
# symmetric_difference_update()      بيطلع الحاجات اللي مش موجوده ف الاتنين مع المعالجه 

# s = { 1 , 2 , 3 ,  "K"}
#a = {"ali" , 1 , 2 , "K" , "m"}

#print(s)               # {1, 2, 3, 'K'}
#s.symmetric_difference_update(a)       
#print(s)              # {'ali', 'm', 3}
 