"""
for n in range (1,6):
    print(2*n-1)
print("_________________________")
for n in range (1,6):
    print (2*n)
print("_________________________")
n=1
while n <10:
    print(n)
    n=n+2
print("_________________________")
import math
x=pow(4,2)
print(x)
print("_________________________")
import math
Area=math.pi*2**4
print (round(Area,2))
print("_________________________")
print (4**2)
print (pow(4,2))
print (4*2)
print("_________________________")
import math
Radie=float(input("Ange cirkelns Radie"))
Area=math.pi*pow(Radie,2)
print(Area,("Kvadratcentimeter"))
print("_________________________")

import math
while True:
    tal=int(input("Skriv ett heltal:"))
    if tal>20:
        print("Kvadratroten är:", math.sqrt(tal))
    else:
        print("Kvadraten är:", math.pow(tal,2))
print("_________________________")

fruits=["Apple","Banana","Cherry"]
for x in fruits:
    print(x)
    if x=="Banana":
        break
print("_________________________")
fruits=["Apple","Banana","Cherry"]
for x in fruits:
    if x=="Banana":
        continue
    print(x)
print("_________________________")
Adj=["Red","Big","Tasty"]
Fruits=["Apple","Banana","Cherry"]
for x in Adj:
    for y in Fruits:
        print(x,y)
print("_________________________")
numbers=[1,2,3,4,5]
Jensen=numbers[:]
print(numbers)
print(Jensen)

numbers=[1,2,3,4,5]
Jensen=numbers[:2]
print(numbers)
print(Jensen)

def my_function(ord):
    for x in ord:
        print(x)
my_function("Jensen")

def my_function(frukt):
    for x in frukt:
        print(x)
my_function(["Apple","Banana","Cherry"])

def längstaOrd(Ord1,Ord2):
    if len(Ord1) > len(Ord2):
        return Ord1
    else:
        return Ord2
print(längstaOrd("Bok","Linjal"))

def längstaOrd(Ord1,Ord2):
    return max(Ord1,Ord2)
print(längstaOrd("Bok","Linjal"))

def längstaNamn(Ord1,Ord2,Ord3):
    if len(Ord1)>len(Ord2) and len(Ord1)>len(Ord3):
        print(Ord1)
    elif len(Ord2)>len(Ord1) and len(Ord2)>len(Ord3):
        print(Ord2)
    else:
        print(Ord3)
längstaNamn("Rasha","Isa","rrrr")


veckodagar=("Måndag","Tisdag","Onsdag","Torsdag","Fredag","Lördag","Söndag")
for dag in veckodagar:
    print(dag)


def my_function(ord):
    for x in ord:
     print(ord)
my_function("Dennis")


import math
Area=math.pi*4**2
print (round(Area,2))
# Utan Decimaler
print(22//3)
# Med Decimaler
print(22/3)
"""


tal=int(input("Tal:"))
summa=0
for x in range(tal+1):
    if summa%2==0:
        print("Jämn")
    else:    
        print("Udda")
