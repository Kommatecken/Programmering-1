# Med break kan vi stoppa slingan innan den har gått igenom alla element. Stoppar vid Banana
fruits=["Apple","Banana","Cherry"]
for x in fruits:
    print(x)
    if x=="Banana":
        break
print("______________________________________")
# Med continue kan vi stoppa den aktuella iterationen av slingan och fortsätta med nästa. Den hoppar över Banana och fortsätter.
fruits=["Apple","Banana","Cherry"]
for x in fruits:
    if x=="Banana":
        continue
    print(x)
print("______________________________________")
# Skriv ett program som skriver ut den följande texten.
# Måste ha 2 listor, en för varje kolumn samt använda for-slingor.
adj=["Red","Big","Tasty"]
fruits=["Apple","Banana","Cherry"]
for x in adj:
    for y in fruits:
        print(x,y)
print("______________________________________")
# Ta reda på om heltalet 1 finns i listan "numbers" eller inte.
numbers=[1,2,3,4]
if 1 in numbers:
    print("Number found in list")
else:
    print("Number does not exist in list")
print("______________________________________")
# Skriv ett program som hoppar över "user3" i listan och skriver ut resten.
users=["User1","User2","User3","User4","User5"]
for i in users:
    if i=="User3":
        continue
    print(i)
print("______________________________________")
# Skriv ett program som går igenom listan Users och tar bort "User1" om den finns i listan.
users=["User1","User2","User3","User4","User5"]
while "User1" in users:
    users.remove("User1")
print(users)
print("______________________________________")
users=["User1","User2","User3","User4","User5"]
if "User1" in users:
    users.remove("User1")
    print(users)
print("______________________________________")
# Att ta bort "User1" med for-kommando. Börjar med att ta bort "user1"
# Går sen igenom listan och skriver ut övriga useres.
users=["User1","User2","User3","User4","User5"]
users.remove("User1")
for x in users:
    print(users)
print("______________________________________")
