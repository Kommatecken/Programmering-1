
städer=["Stockholm","Sundsvall","Göteborg",]
print(städer)
# Lägger till Motala sist i listan
städer.append("Motala")
print(städer)
# Lägger till Motala på index plats 2, övriga flyttas åt höger
städer.insert(2,"Västerås")
print(städer)
# Tar bort elementet med indexvärdet 0 = Stockholm
städer.pop(0)
print(städer)
# Tar bort elementet med värdet Motala
städer.remove("Motala")
print(städer)
# Ersätter elementet med index plats 0 = Stockholm
städer[0]="Eskilstuna"
print(städer)
# Tömmer listan på element
städer.clear()
print(städer)

ämnen=["Matte","Datorteknik","Nätverksteknik"]
ämnen.append("Programmering")
print(ämnen)
ämnen.insert(1,"Nätverksteknologier")
print(ämnen)
ämnen.pop(2)
print(ämnen)
ämnen.remove("Matte")
print(ämnen)
for n in ämnen:
    print(n)
ämnen.clear()
print(ämnen)

while True:
    gissa=input("Gissa på ett heltal mellan 1-100, För att avsluta skriv Quit")
    if gissa=="Quit":
        print("Spelet är avslutat")
        break
    elif gissa=="100":
        print("Grattis du gissade rätt!\nSpelet är nu avslutat")
        break
    elif gissa!=100:
        print("Fel svar!\nFörsök igen")