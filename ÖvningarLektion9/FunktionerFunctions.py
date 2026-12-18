
#Definiera en funktion som beräknar arean av en triangel. Den tar in ”bas” och ”höjd” som parametrar.
#Använd funktionen för att printa arean av en triangel med basen 5 m och höjden 7 m. Arean av en triangel är: bas * höjd/2
def triangelArea(bas,höjd):
    area=bas*höjd/2
    return area
print(triangelArea(5,7),"kvadratmeter")
print("________________________________")
# Definera en funktion som tar in radien av en cirkel som en parameter.
#importa math för att kunna använda math.pi och pow
import math
def cirkelArea(radie):
    area=math.pi*pow(radie,2)
    return area
print (cirkelArea(3),"Kvadratmeter")
print("________________________________")
# Input-Användaren anger radien, använd alltid import math i början för pow och math.pi
import math
def cirkelArea(radie):
    area=math.pi*pow(radie,2)
    return area
r=int(input("Skriv en Radie"))
print(cirkelArea(r),"Kvadarmeter")
print("________________________________")
# I det här programmet sker inmatning inuti funktionen. Därför behöver du inte skicka några värden till funktionen,
# som parametrar, Arean skrivs ut direkt i funktionen.
import math
def cirkelArea():
    r=int(input("Ange en radie"))
    area=math.pi*pow(r,2)
    print(area,"Kvadratmeter")
cirkelArea()
print("________________________________")

# Funktion som tar in tre tal, jämför och retunerar högsta värdet.
def högstaTal(tal1,tal2,tal3):
    return max(tal1,tal2,tal3)
print(högstaTal(3,55,-3))
print("________________________________")
# Man kan även använda if-satsen.
def högstaTal(tal1,tal2,tal3):
    if tal1>tal2 and tal1>tal3:
        return tal1
    elif tal2>tal1 and tal2>tal3:
        return tal2
    else:
        return tal3
print(högstaTal(3,66,-10))
print("________________________________")
# Man kan skicka valfri datatyp (sträng,nummer,lista) som parameter till en funktion och det kommer behandlas
# som samma datatyp i funktionen. skickar man en sträng som parameter kommer den fortfarande vara en en sträng när den
# när den når funktionen.
def my_function(ord):
    for x in ord:
        print(x)
my_function("Jensen")
print("________________________________")
# Exempel med lista
def my_function(frukt):
    for x in frukt:
        print(x)
my_function(["Apple","Banana","Cherry"])
print("________________________________")
# Skapa en funktion som tar in två ord, funktionen jämför orden och retunerar det längsta ordet.
def längstaSträng(ord1,ord2):
    if len(ord1)>len(ord2):
        return ord1
    else:
        return ord2
print(längstaSträng("bok","linjal"))
print("________________________________")
#Exempel2
def längstaSträng(ord1,ord2,key=len):
    return max(ord1,ord2)
print(längstaSträng("bok","linjal"))
print("________________________________")
# Med if exempel
def längstaTal(ord1,ord2,ord3):
    if len(ord1)>len(ord2) and len(ord1)>len(ord3):
        print(ord1)
    elif len(ord2)>len(ord1) and len(ord2)>len(ord3):
        print(ord2)
    else:
        print(ord3)
längstaTal("Rasha","Isa","rrrr")
print("________________________________")
def längstaTal(ord1,ord2,ord3,ord4):
    längd=max(len(ord1),len(ord2),len(ord3),len(ord4))
    if len(ord1)==längd:
        print(ord1)
    if len(ord2)==längd:
        print(ord2)
    if len(ord3)==längd:
        print(ord3)
    else:
        print(ord4)
längstaTal("Rasha","Isa","rrrr","ddddddddd")
print("________________________________")
# Skapa en funktion som tar in en lista av tal som en parameter.
# Funktionen ska addera alla tal i listan och sedan addera 100 till slutsumman.
lista=[100,300,400,3]
def AdderaHundra(lista):
    summa=sum(lista)
    slutsumma=summa+100
    return slutsumma
print(AdderaHundra(lista))
# En annan lösning:
lista=[100,300,400,3]
def AdderaHundra(lista):
    summa=0
    for element in lista:
        summa=summa+element
    slutsumma=summa+100
    return slutsumma
print(AdderaHundra([100,300,400,3]))
print("________________________________")





