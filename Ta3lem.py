# M = "I love python "
# print(M[1::4])    [start : end ] العد بيبدا من صفر 
# print(M[0:5])      [start : end ] العد بيبدا من صفر 
# M = "@##@#@I Love Python#@#@@#"
                                     #########################   STRING METHODS
############## strip()

# print (M.strip("@#"))   # هنا بتشيل كل الفراغات الموجوده 
# print (M.rstrip("@#"))  # هنا  بيشيل الفراغتات اللي علي اليمين 
# print (M.lstrip("@#"))  # بتشيل كل الفراغات اللي علي الشمال 

###########title()

# m = " I love mohamed t-shirt 10 mohamed  "  
# print (m.title())    # بيخلي اول حرف ف بدايه كل كلمه كابتل و لو رقم وراه حرف بيتقلب كابتل #title#

############capitalize()

# m = "i love python and other langues and 4r  "
# print (m.capitalize())                          #capitalize# بيخلي اول حرف ف الجمله كلها هو الكابتل بسسسسس
   
######## zfill() 



# A , B , C , D = "2" ,"22" , "222" ,"2222"
#print(A.zfill(4))
#print(B.zfill(4))               # بيخلي تسلسيل الارقام كلها زي بعض يعن اييي!!!يعن لو هما اكتر حاجه 4 ارقام بيخلي كلهم نفس التسلسل باكتمال الفارغ عدد صفر 
#print(C.zfill(4))
#print(D.zfill(4))



# ########center()    
#                      علشااااااااااان التزيييين
#m = "mohamed"

#print(m.center(11))         # هنا اللي هيطبع الاسم بس حواليه فاضي 
#print(m.center(11 , "#"))    # هنا الاسم هيطبع و عل يمينه و شماله حرف # علشان انا عاطي امر ب ده 
#print(m.center(13 , "@"))  # نفس الحوار هيطبع @ عل اليمين و الشمال 
  
########## count()               لبحث عن عدد الكلمات ف الجمله 

#
# d = "I love python and pHp  becouse python easy "
# print(d.count("python"))    # هنا بيبحث ف كام كلمه موجوده ف الجمله  اسمها بايثون

# k = "I love python and pHp  becouse pHp easy "
# print(k.count("pHp" , 0, 19))   # هيطلع 0 علشان انت محدد البدايه و النهايه 


######## swapcase 
# من الاخر بيقلب الحرف الكابيتل ل اصمول و العكس 

# n = "MOHAMED salah ABOzaid "
# m = "mohamed SALAH aboZAID "
# print(n.swapcase())    # mohamed SALAH aboZAID 
# print(m.swapcase())    # MOHAMED salah ABOzaid 

######## startswith()        
# من الاخر بتسال عل  اول حرف ف الجمله ولو صح يرد ترو ولو غلط ب فولص 

# m = "I love python and pHp  becouse python easy "
# print(m.startswith("I"))                #   true #    # I  هنا بيسال هل الجمله بدايتها               
# print(m.startswith("B"))            #    هنا false 

##############  endswith()
# من الاخر بتسال عل  اخر حرف ف  الجمله ولو صح يرد ترو ولو غلط ب فولص 

# n = "mohamed salah number one !"
# print(n.endswith("!"))           #true 
# print(n.endswith("s"))           #false 


############index()

# m = "I love python "
# print(m.index("e"))          # index number 5 
# print(m.index("e" , 0 , 10 ))   # index number 5 
# print(m.index("e" , 0 , 4 ))  # eroor 
                                     # المهم نستخدم اي index or find !!!!!!!!!!!!!!اكيد find علشان مش بتوقف المشروع


####################find(Substring , start , End )
# n = "I love python "
# print(n.find("e"))          # index number 5 
# print(n.find("e" , 0 , 10 ))   # index number 5 
# print(n.find("e" , 0 , 4 ))     # -1



################rjust(Width , fill Char )

# m = "mohamed"
# print(m.rjust(11))          # هنا حط مسافه عل الشمال 
# print(m.rjust(11 , "@"))   # هنا حط العلامه عل الشمال 


##########   ljust(width , fill Char )

# n = "salah"
# print(n.ljust(11))        # هنا حد المسافه عل اليمين 
# print(n.ljust( 11 , "@"))  # هنا حد العلامه عل اليمين 



##############   splitlines()         ======= \n 


# name_sa = """ mhmd salah 
# ahmed mhmd 
# basmala salah                   # هنا بيخلي الكلام ف كوتيشن 
# gamal ramadan """
# print(name_sa.splitlines())

############   \n


# name_ba = """ mhmd salah\nahmed mhmd\nbasmala salah\ngamal ramadan """       # هنا بلرضو بيخلي الكلام ف كوتيشن بس هنا مختصره اكتر 
# print(name_ba.splitlines())


############# expandtabs()

#g = " hello\tevery\tbody\tI\tlove\tpython"
#print(g)

# one = "I Love Python 3G "
# twe = "I LOVE Python 3g " 
# print(one.istitle())           # true 
# print(twe.istitle())            # false  


# three = ""
# four = "  "
# print(three.isspace())          # false 
# print(four.isspace())           # true 


# five = "i love python "  
# six = " ILove Python "
# print(five.islower())         #true 
# print(six.islower())          #false 



# seven = "mohamed_sa"
# eight = "mohamedsalah21"
# nine = "mo--salaj"

# print(seven.isidentifier())               #TRUE 
# print(eight.isidentifier())               #TRUE 
# print(nine.isidentifier())                # false 


# x = "srcmrr"
# m = " kmxdemd23"

# print(x.isalpha())                      # true 
# print(m.isalpha())                      #false   becose there is number 
# print(X.isalnum())                     # true 
# print(n.isalnum())                     # true 



#################### replace(old value , new value , count )

# m = "hello  mhmd salah mhmd salah "
# print(m.replace("mhmd" , "mohamed"))
# print(m.replace("mhmd" , "mohamed" , 1  ))
# print(m.replace("mhmd" , "mohamed " , 2 ))
   

                                ######################## string formatting ############################ 


#### string formatting old 

# name = "ibrahem "
# age = 96 
# rank = 9 

# print("my name is :  %s amd my age is :  %d and my tall is :  %f " % (name , age , tall ))
# print("My name is : %s\n My number is : %d\n My rank is : %f  " % (name , age , rank ))

# control floating Number 


#Mynumber = 10 
#print("My number is : %d " % Mynumber)          ###هنا بيجيب الرقم بس علشان معمول استرنج 
#print("my number is : %f " % Mynumber)          ### هنا هيطلع اصفار كتير اووووي 
#print("my number is : %.2f " % Mynumber)        ### هنا بنتحكم ف الاصفار بالرقم اللي حتيطه جنب ال f 



# Truncate string 
### التحكم ف الكلمات 
# name_as = "hello people i am mo salah I playing football every day "
# print("Message is %s " % name_as)
# print("message is %.5s " % name_as)

#name = "mohamed"
#age = 18 
#rank = 10
#tall = 180 

# print("My Name is : %s \n My Age is : %d \n My rank is : %f \n My Tall is : %d " %  (name , age , rank , tall ))
#print("my name is %s " % (name))
#print("my age is %d " % (age))
#print("my rank is %f " % (rank))

########string fromatting new 


#m = "salah "
#c = "ali"
#x = 12 
#z = 15
#print("Iam {} my friend {} my rank {:.2f} his rank {:.2f}".format(m,c,x,z))

#name_me = "mohamed "
#age_me = 18
#rank_me = 8
#name_fr = "ali "
#age_fr = 19
#rank_fr = 9 

#print("I am {:s} \n age {:d}\n rank {:.3f}\n frind {:s} \n age him {:d}\n rank him {:.3f}".format(name_me,age_me,rank_me,name_fr,age_fr,rank_fr))

#m = "mohamed"
#v = "python"
#y = 15 

#print("my name is {} I am {} developer with {:d} Years Exp ".format(m,v,y))
  

# control floating point Number 

#mynumber = 15 
#print("my number is : {:d}".format(mynumber))           #هنا الرقم بسس 
#print("my number is : {:f}".format(mynumber))           # هنا الرقم و ف اصفار كتييررر 
#print("my number is : {:.2f}".format(mynumber))         # هنا رقم وانت اللي محدد الاصفار 


#  Truncate string 

# My_erorr = "I am mohamed I study in unvirsty my exp is 7 years"
#print("Message is {}".format(My_erorr))
#print("Message is {:.12s}".format(My_erorr))       # تقطيع الجمله علي حسب الرقم 


# format Money 
#هنا بيقطع الرقم كل 3 ارقام مع بعض 

#Mymoney = 500165200
#print("My Money in Bank Is : {:d}".format(Mymoney))
#print("My Money in Bank Is : {:_d}".format(Mymoney))
#print("My Money In Bank Is : {:,d} ".format(Mymoney))


# ReArrange Items 

#a , b , c = "one" , "two" , "three"
#print("Hello {} {} {}".format(a,b,c))   # Hello one twe three 
#print("Hello {2} {0} {1}".format(a,b,c ))   # Hello three one twe                     #هنا احنا عدينا بطريقه index 
#print("Hello {1} {0} {2}".format(a,b,c))     # Hello two one three 



#x ,y ,z = 10 , 20 , 30
#print("Hello {} {} {}".format(x,y,z))    # hello 10 20 30 
#print("Hello {1:d} {2:d} {0:d}".format(x,y,z))   # Hello 20 30 10 
#print("Hello {0:f} {2:f} {1:f}".format(x,y,z))      # Hello 10.00000 30.00000 20.00000
#print("Hello {1:.2f} {0:.3f} {2:.4f}".format(x,y,z))  # Hello 20.00 10.000 30.0000


### ##################################  format in Version 3.6 +           ################## الاكثر سهوله و مرونه############################

#myname = "mohamed"
#myage = 18 
#print("My Name is : {myname} and my age is : {myage}")    # my name is : {myname} and my age is : {myage}
#print(f"My name is : {myname} and my age is : {myage}")   # my name is : mohamed and my age is : 18       # الاختلاف هنا ف حرف f 


#m = "mohamed"
#v = "python"
#y = 15 

#print(f"my name is {m} I am {v} developer with {y} Years Exp ")



#my_name = "mohamed"
#my_age = 18 
#my_addres = "mansoura"

#print(f" My Name is {my_name} \n My Age is {my_age} \n My addres is {my_addres}")


###################### Numbers #######################


##integers      - الارقام الطبيعيه + او 

#print(type(100))            #int
#print(type(-100))           #int 

## float            الارقام العشريه 

#print(type(66.55))      # float 
#print(type(-55.20))     # float 

## complex 

#mycomplex = 3+5j 

#print(type(mycomplex))    # COMPLEX 
#print(" real part Is : {}".format(mycomplex.real))      # 3.0
#print(" imaginary part Is : {}".format(mycomplex.imag))   # 5.0


# [1] You can convert from Int to float or complex
# [2] You can convert from float to Int or complex 
#[3] You can not convert complex to Any type 

# int to float and complex 

#print(200)                   # 200
#print(float(200))           #200.0
#print(complex(200))         # (200.0j)

# float to int and complex 

#print(201.55)               # 201.55
#print(int(201.55))          # 201 
#print(complex(201.55))      # (201.55+0j)

# complex to int and float 
#print(20+5j)           # 20+5j
#print(int(20+5j))         # error
#print(float(20+5j))          # error 




#############  Arithmetic operators 


# Addition 

#print(50 + 100)         #150
#print(150 + 12.12)         # 162.12

# subtraction 

#print(20 - 40)        # 20
#print(-20 - -20 )     # 0
#print(102.63 - 12.6 )    # 90.03 


# multiplication 

#print(210 * 32 )        # 6720
#print(2 + 8 * 4 )      # 34 
#print( (2 + 8 ) * 4 )   # 40 


# Division 

#print( 140 / 7 )      # 20.0 
#print(int (140 / 7 ))    # 20 
#print(complex(140 / 7 ))    # (20+0j)

# modulus     باقي القسمه 

#print(52 % 5 )          # 2 
#print(20 % 4  )         # 0 



# Exponent   الاس 

# print( 2 ** 3 )    # 8
#print( 32 ** 2 )   # 1024 


# floor Division 

#print(100 // 20 )    #5
#print( 102 // 20 )   # 5
#print(150 //5 )     # 30
#print(155 // 5 )   # 21 




















