#--------------------
# -- file Handling---
#--------------------
# "a" Append  Open File For Appending Values , Create file if not exists 
# "r" Read  [Default Value] Open file For Read And Give Error if file is Not Exists
# "w" Write open  File For Writing, Create File If Not Exists 
# "x" Create  Create File, Give Error If File Exists 
#--------------------------------------------------

 
'''import os 

print(os.getcwd())    # main current working Directory 

print(os.path.dirname(os.path.abspath(__file__)))  # Directory for the opened file 
# بيطلب منك اسم الملف 

# change Current Working Directory 

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# print(os.path.abspath(__file__))  
# هنا باص  و اب باص بيجيب ليك المسار بتاع الملف '''

# file = open(r"C:\Users\MoSalah\OneDrive\Desktop\python\mohamed.txt")

#-------------------------------------------------
#---------file Handling =>>>> Read file ----------
#-------------------------------------------------

#myfile = open(r"C:\Users\MoSalah\OneDrive\Desktop\python\mohamed.txt" , "r")

#print(myfile)      # file data object 
#print(myfile.name) # name 
#print(myfile.mode)  
#print(myfile.encoding)


# print(myfile.read(20))
#print(myfile.readline())
#print(myfile.readline())
#print(myfile.readline())

#print(myfile.readlines())
#print(type(myfile.readlines()))


#ُEx: 

#myfile = open(r"C:\Users\MoSalah\OneDrive\Desktop\python\mohamed.txt" , "r")

#for line in myfile:

#    print(line)

#    if line.startswith("06"):

#        break
#myfile.close()

#--------------------------------------------------------------
#------- file handling =>>>> write and append in file ---------
#--------------------------------------------------------------

####################### write###################

# هنا بتنشأ الملف وتكتب فيه الكلام اللي انت عايزه
#myfile = open(r"C:\Users\MoSalah\OneDrive\Desktop\python\salah.txt", "w")
#myfile.write("hello\n")
#myfile.write("second line")

################# writeline########################

#mylist = ["Mo\n", "Ahmed\n", "Sayed\n"]

#myfile =open(r"C:\Users\MoSalah\OneDrive\Desktop\python\mohamed.txt" , "w")
#myfile.writelines(mylist)
# هنا احنا عملنا ليستت وبعد كدا انشانا فايل وخلناه يطبع جواه 


############# append#############
# هنا بياخد عل القديم يعن لو عملت 2 مسافه وجيت تدخل حاجه جديده هينزل سطرييين

#myfile = open(r"C:\Users\MoSalah\OneDrive\Desktop\python\mohamed.txt", "a")
#myfile.write("hello\n")
#myfile.write("second line")


#--------------------------------------------
#-------file Handling =>>>>> imporanat info--
#--------------------------------------------



my_string = "0123456789"
print(my_string[-2:-6:-2])