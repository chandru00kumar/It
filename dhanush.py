"""#integervalue
a=5
print(a)
#datatype
print(type(a))
y="hello world"
#display y:
print(y)
#booleandatatype
a=6
print(a>7 or a<8)
print(not a>5)
print(not(a>7 and a<8))
#arithmeticoperations
a= int(input("enter a number"))
b= int(input("enter b number"))
c=a+b
print(c)
# flie handling

f=open( "somi.txt","r")
print(f.read())
f.close()

f=open ("somi.txt","r")
print (f.readline())  
f.close()

f=open ("somi.txt","r")
print (f.readlines())  
f.close()


f=open ("somi.txt","w")
f.write("\n this is python file") 
f.close()

f=open ("somi.txt","a")
f.write("\n this is python file")
f.close()

# oops

class student:
    college="ABC college"
    def study (self):
        print("student is studying")
giri=student()
parthi=student()
print(giri.college)
giri.study()
print(parthi.college)
parthi.study()

class student:
    def study(self):
        print("student is studying")
giri=student()
giri.study()

class student:
    def __init__ (self,name):
        self.name=name 
giri= student("Giri")
print(giri.name)

class student:
    def __init__(self):
        self.name="giri"
    def display(self):
        print(self.name)
giri=student()
giri.display()

class animal:
    def sound(self):
        print("animal make a sound")
class dog (animal): pass
dog=dog()
dog.sound()

class dog:
    def sound(self):print("Brak")
class cat:
    def sound(self):print("Mewo")
class birds:
    def sound(sefl):print("kichu Kichu")

rows=10
for i in range(1,rows+1):
    for j in range (rows-i):
     print(" ",end=" ")
    for k in range(2*i-1):
       print("*", end=" ")
    print()
for i in range(rows-1,0,-1):
    for j in range (rows-i):
       print(" ",end=" ")
    for k in range(2*i-1):
       print("*",end=" ")
    print()     """


import mysql.connector
import pandas as pd
conn=mysql.connector.connect ( 
    host="local host",
    user="root",
    password="ROOT",
    base="it"
)
print("connection successful")
query="select*from students"
df=pd.read_sql(query,conn)
print(df)
conn.close()