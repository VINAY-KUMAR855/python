"""class student():
    num=0
    def __init__(self,name,age):
        student.num+=1
        self.name=name
        self.age=age
        

student1=student("vinay",18)
student2=student("varun",15)

print(student1.name)
print(student.num)"""

'''class Number:
    even=[]
    odd=[]
    def __init__(self,num):
        self.num=num
        if num%2==0:
            Number.even.append(num)
        else:
            Number.odd.append(num)

num1 = Number(12)
num2 = Number(13)
num3 = Number(24)
print(Number.even)
print(Number.odd)'''

'''def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def multi(a,b):
    return a*b
def div(a,b):
    return a/b

if __name__=='__main__':
    print("it is main")'''

class person:
    def __init__(self,name ,age):
        self.name = name
        self.age = age
    @staticmethod
    def hello():
        print("hello python")
    '''def SetValue(self,name,age):
        self.name = name
        self.age = age'''
    def GetValue(self):
        print(f"name is {self.name} and age is {self.age}")



p=person("vinay",21)
p.GetValue()

p.hello()