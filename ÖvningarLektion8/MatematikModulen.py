# För att använda den måste man skriva:import math för att kunna använda funktionerna.
# sqrt räknar ut (squareroot) kvadratroten.
import math
x=math.sqrt(64)
print(x)
# Eller
import math
print(math.sqrt(64))
print("_________________________________")
# math.pi
import math
x=math.pi
print(x)
# Eller
import math
print(math.pi)
print("_________________________________")
# Räkna ut en cirkels area som har en radie på 4cm
import math
Area=math.pi*pow(4,2)
print(Area)
print (round(Area,3))
print("_________________________________")
# Utveckla programmet så användaren kan ange cirkelns radie. 
import math
radie=float(input("Ange cirkelns radie"))
Area=math.pi*pow(radie,2)
print(Area,"Kvadratcntimeter")
print("_________________________________")

