# Vad gör detta program? Programmet bryter när beräkningen blir=3
i=0
while i <5:
    print ("This number is:",i)
    i=i+1
    if i == 3:
        break
print ("The end")
print("____________________________________")
# Upprepear inmatnig tills man skriver quit.

"""while True:
    var=input("Please write anything. Enter quit when exiting:")
    if var!="quit":
        print(var)
    else:
        print ("Programmet har avslutats")
        break
"""        
print("____________________________________")
 # Upprepar inmatning tills man skriver quit, avslutar utan att visa meddelande att programmet har avslutats ex2   
 #var=variabel
"""
print("____________________________________")
while True:
    var=input("Please write anything.Enter quit when exiting.")
    if var=="quit":
        break
    else:
        print(var)
"""
print("____________________________________")
for bokstav in "jensen":
    if bokstav=="s":
        break
    print(bokstav)
print ("The End")
print("____________________________________")
i=0
while i<6:
    i=i+1
    if i==3:
        continue
    print(i)
print("____________________________________")
for val in "Jensen":
    if val=="e":
        continue
    print (val)
print("The end")

