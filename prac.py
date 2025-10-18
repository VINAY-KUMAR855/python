'''num_pad = ((1,2,3),
           (4,5,6),
           (7,8,9),
           ("*",0,"#"))
for i in num_pad:
    for j in i:
        print(j,end=" ")
    print()'''

#------dictionary------

#name={"vinay":23 , "varun":22, "rupa":21}
#print(name.get("ex"))
'''if name.get("ex"):
    print("that is exit")
else:
    print("that is does not exit")'''
#name.pop("vinay")
#name.popitem()
#name.update({"nage":20})
#name.clear()
#print(name.keys())
#print(name.values())
#print(name.items())
#for keys in name.values():
#    print(keys)

'''for i in name.items():
    print(i)
for key , value in name.items():
    print(f"{key}:{value}")'''
"""a={1:12,2:23}
if 3 not in a:
    print("hii")"""
#-----*args----
#values are tuple

"""def add(*args):
    total=0
    for i in args:
        total+= i
    return total
x=add(1,2,3)
print(x)"""

#-----**kwargs-----
# values are dictionary

"""def address(**hii):
    for key,value in hii.items():
        print(f"{key}:{value}")

address(street="new road",city="vzm",state="ap")"""

#-----match case statement(switch)

'''def week(day):
    match day:
        case 1:
            return "sunday"
        case 2:
            return "monday"
        case 3:
            return "tuesday"
        case 4:
            return "wednessday"
        case _:
            return "not a valid day"
print(week(1))'''

#---module
#import math
#import math as m
#from math import pi
#print(math.pi)

#---classes and objects----

"""class car:
    def __init__(self, model, year, color,for_sale):
        self.model=model
        self.year =year
        self.color=color
        self.for_sale=for_sale
    def drive(self):
        print(f"You drive a {self.model}")
    def stop(self):
        print(f"You stop the {self.model}")

car1=car("tata",2024,"read",False)

car1.drive()
car1.stop()"""

"""class student:
    year=2014
    num = 0
    def __init__(self,name,age):
        self.name=name
        self.age=age
        student.num +=1
    

student1=student("vinay",17)
student2=student("varun",15)

#print(student1.name)
#print(student1.age)
#print(student1.year)

print(student.num)"""

#---inheritance----

"""class animal:
    def __init__(self, name):
        self.name=name
        self.is_live=True
    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is eating ")

class dog(animal):
    pass

class cat(animal):
    pass
class mouse(animal):
    pass

d=dog("puppy")
print(d.name)
d.eat()"""

"""class car:
    def __init__(self,model, year, color):
        self.model=model
        self.year=year
        self.color=color

car1=car("Tata",2021,"red")
car2 = car("Suzuki",2024,"white")
print(car1.model)"""

"""class can:
    b=10
    print("hello world")
    def display(self):
        print("hello")
    def run(self):
        a=10
        print("hello",a)
    def hii(self,a):
        self.a=a
        print("hello a",a)
    def __init__(self,name,age):
        self.name=name
        self.age=age
a=can("vinay",23)
print(a.b)

a.display()
a.run()
a.hii(23)

print(a.age)"""

#inheritance

"""class Animals:
    def __init__(self,name):
        self.name=name
        self.is_alive=True
    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is asleep")

class Dog(Animals):   
    def speak(self):
        print("bow")
class Cat(Animals):
    def speak(self):
        print("meaw")

dog=Dog("dog")
cat = Cat("cat")
print(dog.is_alive)
print(cat.name)
dog.eat()
dog.speak()"""

"""#multiple inheritance
#multable inheritance
class parent1():
    def sleep(self):
        print(f"{self.name} is sleeping")
class parent():
    def __init__(self,name):
        self.name=name
    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")

class child1(parent):
    pass
class child2(parent):
    pass

a=child1("vinay")
b=child2("varun")
print(a.name)
print(b.name)
a.eat()
a.sleep()"""

#----super()
"""class shape:
    def __init__(self,color,is_filled):
        self.color=color
        self.is_filled=is_filled
class square(shape):
    def __init__(self,width,color,is_filled):
        super().__init__(color,is_filled)
        self.width=width

class circle(shape):
    def __init__(self,radius,color,is_filled):
        super().__init__(color,is_filled)
        self.radius=radius
        

Circle=circle(23,"red",True)
print(Circle.color)"""

"""class Car():
    def drive(self):
        print("You drive a car")
    def stop(self):
        print("Stop the car")
car1=Car()
car1.drive()"""

"""class Number:
    evens = []
    odds = []
    def __init__(self,num):
        self.num = num
        if num%2==0:
            Number.evens.append(num)
        else:
            Number.odds.append(num)
number1 = Number(24)   
number2 = Number(21)
number3 = Number(20)         
print(Number.odds)"""
#--------- 
'''class Student:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def avg(self):
        return (self.a+self.b)/2

s1=Student(12,14)
print(s1.avg())'''

#-----polymorphisim
#inheritance
"""class Shape:

    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius**2

class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        return self.side**2

class Pizza(Circle):
    def __init__(self,topping,radius):
        super().__init__(radius)
        self.topping=topping
        
shapes = [Circle(4),Square(5),Pizza("papernol",15)]

for i in shapes: 
    print(i.area())"""
#duck typing

class Animal:
    alive = True
class Dog(Animal):
    def speak(self):
        print("Woof!")
class Cat(Animal):
    def speak(self):
        print("Meow")
class Car:
    alive=False
    def speak(self):
        print("Hook!")

animals=[Dog(),Cat(),Car()]

for i in animals:
    i.speak()
    print(i.alive)

#---------Static methods
#instance & Static metod

'''class Employee:
    def __init__(self,name,position):
        self.name=name
        self.position=position
    #instance
    def get_info(self):
        return f"{self.name} = {self.position}"
    #Static
    @staticmethod
    def is_valid_position(position):
        valid_positions = ["manager", "Cashier", "Cook", "Janitor"]
        return position in valid_positions

employee1=Employee("vinay","manager")
employee2=Employee("varun","Cashier")
employee3=Employee("raju","Cook")
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())

print(Employee.is_valid_position("Cook"))
print(Employee.is_valid_position("teacher"))'''

#------class methods:allow operations related to class itself
'''class Student:
    count = 0
    def __init__(self,name,gpa):
        self.name=name
        self.gpa=gpa
        Student.count +=1
    #instance method
    def get_info(self):
        return f"{self.name} {self.gpa}"
    @classmethod
    def get_count(cls):
        return f"Total number of students: {cls.count}"

s1=Student("vinay","8.2")
s2=Student("varun","4.0")
s3=Student("raju","8.5.9")

print(Student.get_count())'''


