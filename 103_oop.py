'''
class Book:

    def __init__(self,title,author,year):

        self.title = title
        self.author = author
        self.year = year 

    def Print(self):

        print(f"title:{self.title} ,auther :{self.author} , year : {self.year} " )
        
    def display_info(self):
                
        print(f"title:{self.title} ,auther :{self.author} , year : {self.year} " )


book1 = Book("1984", "George Orwell", 1949)

book1.Print()
book1.display_info()
        
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return (f"Name: {self.name}, Age: {self.age} years")

person = Person("Ahmad", 25)
print(person)

'''


'''class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return (f"Name: {self.name}, Age: {self.age} years")

person = Person("Ahmad", 25)
print(person)
'''

'''
class Book:
    def __init__(self, title, isbn):
        self.title = title
        self.__isbn = isbn
    
    def set_isbn(self, isbn):
        if len(str(isbn)) == 10:
            self.__isbn = isbn
        else:
            print("ISBN must be 10 digits!")
    
    def get_isbn(self):
        return self.__isbn

book = Book("Python Basics", 1234567890)
print(f"Title: {book.title}")
print(f"ISBN: {book.get_isbn()}")

book.set_isbn(9876543210)
print(f"Updated ISBN: {book.get_isbn()}")

book.set_isbn(123)
'''

'''
class User:
    def __init__(self, name, role, id):
        self.name = name
        self.role = role
        self.id = id
    
    def display_info(self):
        return f"Name: {self.name}, Role: {self.role}, ID: {self.id}"

class Student(User):
    def __init__(self, name, role, id, major):
        super().__init__(name, role, id)
        self.major = major
    
    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, Major: {self.major}"

student = Student("Ali", "Student", "S123", "Computer Science")
print(student.display_info())

'''


# انواع ال methodes  

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# الاستخدام:
s = Student("Nora", 21)


