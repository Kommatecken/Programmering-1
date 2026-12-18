# skriv ett program som tar ett heltal n som indata
# och beräknar samt skriver ut summan av alla heltal från 1 till n
# enligt följaden formel:

while True:
    n=int(input("Enter n:"))
    summan=0
    counter=1
    while counter <=n:
     summan=summan+counter
     counter=counter+1
    print ("The sum is:",summan)

