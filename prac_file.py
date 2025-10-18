'''import os

file_path = "/home/majji-vinaykumar/Documents"

if os.path.exists(file_path):
    print(f"The location '{file_path}' exist")
    if os.path.isfile(file_path):
        print("That is a file")
    elif os.path.isdir(file_path):
        print("It is a folder")
else:
    print("The location does not exist")'''

'''
class Bank:
    def __init__(self,acnum,balance):
        self.acnum=acnum
        self.balance = balance
    def Withdraw(self,draw):
        self.balance -= draw
    def Deposit(self,depo):
        self.balance += depo
    def Amount(self):
        print("Your balance is",self.balance)
    
p1=Bank(123,2000)
p2 = Bank(234,1000)

p1.Deposit(2000)

p1.Amount()'''

'''class Person:
    def __init__(self,name,id,year):
        self.name = name
        self.id = id
        self.year= year
    def name(self):
        print(self.name)

class Teacher(Person):
    def __init__(self,name,id,year,salary):
        self.salary=salary
        Person.__init__(self,name,id,year)
    def hobi(self):
        print("Cricket")
class Student(Person):
    def __init__(self,name,id,year,GPA):
        self.GPA = GPA
        Person.__init__(self,name,id,year)
    def hobi(self):
        print("tennis")'''

'''
class Teacher:
    def __init__(self,name,id,year,salary):
        self.name = name
        self.id = id
        self.year= year
        self.salary = salary
    def name(self):
        print(self.name)
    def hobi(self):
        print("Cricket")

class Student:
    def __init__(self,name,id,year,GPA):
        self.name = name
        self.id = id
        self.year= year
        self.GPA = GPA
    def name(self):
        print(self.name)
    def hobi(self):
        print("tennis")'''


'''class Parent:
    def __init__(self):
        print("This is parent class")

    def method(self):
        print("This is parent class")    
class Child(Parent):
    def __init__(self):
        print("This is child class")
    def method(self):
        Parent.method(self)
        super().method()
        print("This is child class")
c = Child() 
c.method()'''

"""class Parent:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        print("This is parent class",a)   
class Child(Parent):
    def __init__(self,a,b):
        Parent.__init__(self,a,b)
        print("This is child class",b)
c = Child(10,20)"""

'''class Mobile:
    def __init__(self,price,model):
        self.price = price
        self.model = model
        print("vinay")
    def dis(self):
        print(self.price*(10%100))
    def disp(self):
        print("model is",self.model)

class Vivo(Mobile):
    def __init__(self,model,price):
        Mobile.__init__(self,model,price)
        print("kumar")
    def dis(self):
        print(self.price*(15/100))

vivo = Vivo(1000,"Y29")
vivo.dis()'''

#abstraction
#public
'''class Parent:
    a = 0
    def method(self):
        print(self.a)
class Child(Parent):
    def method1(self):
        print(self.a)
o1 = Parent()
print(o1.a) 
o1.method()
o2 = Child()
print(o2.a)
o2.method1()'''
#protected -- used in prarent and child class by using _
"""class Parent:
    _a = 0
    def method(self):
        print(self._a)
class Child(Parent):
    def method1(self):
        print(self._a)
o1 = Parent()
print(o1._a) 
o1.method()
o2 = Child()
print(o2._a)
o2.method1()"""
#private--used only parent class not use in child class ao objects
'''class Parent:
    __a = 10
    def method(self):
        print(self.__a)
class Child(Parent):
    def method1(self):
        print(self._Parent__a)
o1 = Parent()
o1.method()
print(o1._Parent__a)

o2 = Child()
o2.method1()
print(o2._Parent__a)'''
#abstraction
'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("It is concreate method ")
    @abstractmethod
    def method3(self):
        pass
    
class B(A):
    def method1(self):
        print("It is method 1")
    def method3(self):
        print("It is method 3")

o=B()
o.method1()
o.method2()
o.method3()'''
#abstract class act as blueprint or template 
'''from abc import ABC, abstractmethod
import math
class Poly(ABC):
    @abstractmethod
    def sides(self):
        pass
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
    def figure(self):
        return 'it is 2D figure'

class Rect(Poly):
    def sides(self, l, b):
        self.l = l
        self.b = b
    def area(self):
        return self.l*self.b
    def perimeter(self):
        return 2*(self.l+self.b)
    def hii(self):
        return 'it is 4 side'
class Triangle(Poly):
    def sides(self, a, b,c):
        self.a = a
        self.b = b
        self.c = c
    def area(self):
        s = self.perimeter()
        return math.sqrt(s*(s-self.a)*(s-self.b)*(s-self.c))
    def perimeter(self):
        return (self.a+self.b+self.c)/2
    def hii(self):
        return 'it is 3 side'

r = Rect()
r.sides(10,20)
t=Triangle()
t.sides(10,20,30)
for i in [r, t]:
    print(i.area())
    print(i.perimeter())
    print(i.hii())
    print(i.figure())'''
#types of variables
#static or class variable
'''class A:
    a = 10
    b = 20
    def hii(self):
        print(A.a)
        print(self.a)
A.c = 30#assign var
print(A.a,A.b,A.c)
o =A()
print(o.a)
o.hii()
A.a = 100
print(A.a)'''
#instance
'''class A:
    def __init__(self,a ,b):
        self.var1 = a #instance
        self.var2 = b
    def update(self,asi):
        self.var1 = asi

o = A(10,20)
print(o.var1)
o.var3 = 30
o.var4 = 40
print(o.var3)
o.var1 = 300
print(o.var1)
o.update(2000)
print(o.var1)'''
#----type of methods------
#instant method--inside class all are instant methods
'''class Employee:
    A =20
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def method1(self):
        print("it is instant method")
    def method2(self,a,b):
        self.a = a
        self.b = b 
        print(self.a , self.b)
    def method3(self):
        print("it is instant method")
    def u_name(self,up):
        self.name = up
    def delete(self):
        del self.name
    def delclass(self):
        del self.__class__.A
    def u_class(self,upd):
        self.__class__.A = upd

o = Employee("vinay",17)
o.delete()
print(o.name)'''
#class methods--for class level operations and factorymethods
'''class Student:
    c = "IIIT"
    @classmethod
    def c_method1(cls):
        print("class method was created")
        print(cls.c)
    @classmethod
    def u(cls,new):
        cls.c = new
        del cls.c
        print(cls.c)
Student.c_method1()
s1 = Student()
s1.c_method1()
s1.u("IIIT ONG")
print(s1.c)
'''
'''import datetime as d
class Student:
    def __init__(self,name , age):
        self.name = name
        self.age = age 
    
    @classmethod
    def AgeAsYear(cls,name,age):
        print(name,d.datetime.now().year-age)

s1 = Student("vinay",30)
print(s1.name,s1.age)
s2 = Student("varun",2007)
s2.AgeAsYear("varun",2007)'''
#static methods--used for general operations
'''class Calculator:
    @staticmethod
    def add(a,b):
        return a+b
    @staticmethod
    def sub(a,b):
        return a-b
print(Calculator.add(10,20))
print(Calculator.sub(20,10))
c = Calculator()
print(c.add(10,20))
print(c.sub(20,10))'''
#--------
#dunder methods---default methods
'''
class Book:
    def __init__(self,title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    def __lt__(self,other):
        return self.num_pages < other.num_pages
    def __gt__(self,other):
        return self.num_pages > other.num_pages
    def __add__(self,other):
        return f"{self.num_pages + other.num_pages} pages"
    def __contains__(self, keyword):
        return keyword in self.title or self.author
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"key '{key}' was not found"

book1 = Book("habit","j.clear",310)
book2 = Book("people","leo",223)
book3 = Book("win","kera",172)
print(book2)
print(book1 == book2)
print(book2<book1)
print(book1 > book2)
print(book2+book3)
print("kera" in book3)
print(book1["title"] , book2["author"], book3["num_pages"], book1["audio"])'''
#---@property decorator---decorator used todefine a method as a property(it can accessed like a attribute) )
#        benifits :add additional logic when read, write, or delete attribute
#        gives you getter, setter, and deleter method
'''
class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height
    #getter
    @property
    def width(self):
        return f"{self._width:.1f}cm"
    #setter
    @width.setter
    def width(self,new_width):
        if new_width>0:
            self._width = new_width
        else:
            print("width must be greater than zero")
    @width.deleter
    def width(self):
        del self._width
        print("width was deleted")
    

rectangle = Rectangle(3, 4)
print(rectangle._width)
print(rectangle.width)
rectangle.width = 0
del rectangle.width'''


#------
'''import datetime as d

date = d.date(2030, 2,1)
today = d.date.today()

time = d.time(12,30,20)
now = d.datetime.now()
now = now.strftime("%H:%M:%S    %m-%d-%-y")

target_time = d.datetime(2020, 1, 2, 12, 30, 1)
curren_time = d.datetime.now()

if target_time<curren_time:
    print("target passed")
else:
    print("target not passed")'''

#multithrading--used to perform multiple tasks concurrently. Thread(target=my_function)
'''
import threading
import time

def walk_dog(name):
    time.sleep(5)
    print(f"You finish walking {name}")

def take_out_trash():
    time.sleep(2)
    print("you take out the trash")

def get_mail():
    time.sleep(4)
    print("you get the mail")


#walk_dog()
#take_out_trash()
#get_mail()

chore1 = threading.Thread(target=walk_dog, args=("scooby",))  #arguments pass as a tuple
chore1.start()

chore2 = threading.Thread(target=take_out_trash)
chore2.start()

chore3 = threading.Thread(target=get_mail)
chore3.start()

chore1.join()
chore2.join()
chore3.join()

print("all tasks are completed")'''

#---how to connect to an API using python-----
'''import requests

base_url = "http://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    if response.status_code ==200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print(f"Failed to retieve data {response.status_code}")

pokemon_name = "pikachu"
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print(f"Name : {pokemon_info["name"]}")
    print(f"ID   :{pokemon_info["id"]}")
    print(f"Height: {pokemon_info["height"]}")
    print(f"Weight: {pokemon_info["weight"]}")
'''
#----------working wi PyQt5 or GUI--------

'''import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()'''

