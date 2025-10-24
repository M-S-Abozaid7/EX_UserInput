#my_owner = [ "mohamed " , "salah " , "one " , "arwa " , 12 , 210.23 , True ]
#print(my_owner)     # [ "mohamed " , "salah " , "one " , "arwa " , 12 , 210.23 , True ]
#print(my_owner[0])   # mohamed 
#print(my_owner[1])    # salah 
#print(my_owner[-1])   # true 
#print(my_owner[-3])      # 12 
#print(my_owner[0::3])  # [ 'mohamed' , 'arwa' , 'True' ]
#print(my_owner[1:6])     # ['salah' , 'one' , 'arwa' , 12 , 210.23 ] 
#print(my_owner[4:7])          # [12 , 210.23 , True ]
#print(len(my_owner))          # 7

# my_ex = [12*4 , 21-2 , 14+45 , " 12+54 " , " moo9" , " CR7 "]
#print(my_ex[1])         #19 
#print(my_ex[0 ])       # 48 
#print(my_ex[3])        # 12+54


#########   lists  Methods

'''
# oppend( )          لايضافه عنصر للمجموعه 

my_fri = ["mhmd" , " ali " , " ahmed " , " magdy " ]
#my_des = [ " abo " , " amr " , " bakr "]
#print(my_fri[0])       # mhmd 
#my_fri.append(" alaa")       # هنا انا اعطيت له الامر ان يضيفه مع المجموعه 
#print(my_fri)     # ["mhmd" , " ali " , " ahmed " , " magdy " , "alaa " ]
my_fri.append(210.00)
#my_fri.append(230)
#my_fri.append("eslam ")
#print(my_fri)
#print(my_fri[0:4]) # ["mhmd" , " ali " , " ahmed " , " magdy " ]
#print(my_fri[3:7]) # ["magdy " , " alaa " , 210.0 , 230 ]
#my_fri.append(my_des)    # هنا انا ضفت ميثود كامله للميثود القديمه 
#print(my_fri)   # ['mhmd', ' ali ', ' ahmed ', ' magdy ', ' alaa', 210.0, 230, 'eslam ', [' abo ', ' amr ', ' bakr ']]
#print(my_fri[8])   # [' abo ', ' amr ', ' bakr ']
#print(my_fri[8][0])   # abo  هنا انا طلبت الانديكس رقم صفر ف رقم تمانيه 
#print(my_fri[7][1])   #  s 

'''

'''
# extend ( )          [] بتعمل اضافه للمجموعات من غير ما تحط 

A = [12, 23, 54, 410]
B = ["one ", " twe "]
C = [" N ", " W "]

A.extend(B)
A.extend(C)
print(A)
print(A[1:4])
'''
# remove ( )      لايزاله عنصر بتكتب القيمه

#m_n = [ "mo " , " 21 " , " salah " , "21 " , "mo " , " 21 "]
#m_n.remove("mo ")
# m_n.remove("21")
#print(m_n)


# sort()               ل ترتيب العناصر

# M = [ 21 , 23 , 0 ,-12 , -100 , 210 , 23.02 ]
#M.sort()
#print(M)            # [-100, -12, 0, 21, 23, 23.02, 210]
#M.sort(reverse=False)             # هنا بيرتب من الصغير ل الكبير 
#rint(M)             # [-100, -12, 0, 21, 23, 23.02, 210]
#M.sort(reverse=True)             # من الكير ل الصغير 
#print(M)             # [210, 23.02, 23, 21, 0, -12, -100 ]

#my_ex = [ "X" , "B" , "A" , "Q" , "U"]
#my_ex.sort(reverse=True)
#print(my_ex) # ['X', 'U', 'Q', 'B', 'A']
#my_ex.sort(reverse=False)
#print(my_ex)     # ['A', 'B', 'Q', 'U', 'X']


# reverse()                    # بيشقلب بس بيجيب اللي ف الاول ف الاخر و العكس

#MN_BV = [ 120 , "mosalah" , 230 , 874 , "Galy"]
#MN_BV.reverse()
#print(MN_BV)       # ['Galy', 874, 230, 'mosalah', 120]


# clear()            بيشيل كل اللي ف الاراي 

#BM_W = [ 12 , 21 , 54 ]
#BM_W.clear()
#print(BM_W)    # []

# copy()       بيعمل كوبي للاصل بس لو عدلت فيه هو ملهوش دعوه 

#NB_V = [1 , 23 , 54 ]
#MJ_V = NB_V.copy()

#print(NB_V)         # [1, 23, 54]
#print(MJ_V)         # [1, 23, 54]


#NB_V.append(12)          # هنا انا ضفت عنصر لل ليست الاصليه  

#print(NB_V)              # [1, 23, 54, 12]     هنا هيضيف العنصر اللي ضفته 
#print(MJ_V)            # [1, 23, 54] هنا مش هيضيف العنصر اللي ضفته علشان هو بيعمل كوبي للاصل بس 


# count()  بيعد عدد العنصر ف المجموعه

#N = [ 12 , 10 , 21 , 12 , 12 , 10 ]
#print(N.count(12))       # 3 

#M = [ 10 , 23 , 44 , 55 , 44 ]
#print(M.count(55))      # 1 


# index()     رقم الاندكس

#V = ["mo" , "salah" , "ziad" , "ahmed"] 
#print(V.index("mo"))         # 0
#print(V.index("ahmed"))    # 3 


# insert()

#K = [1 , 2 , 5 , 8 , 9 , 7 ]
#K.insert(0, 5)       # [5, 1, 2, 5, 8, 9, 7]
#K.insert(-1 , 87 )
#print(K)           # [1, 2, 5, 8, 9, 87, 7] 


# pop()          بتمسح ب الاندكس بس بترجعه 
# G = [ 1 , 2 , 6 , 8 , " mo " ]
#print(G.pop(0))   # 1
#print(G.pop(-1))   # mo 
#print(G.pop(2))   # 8
