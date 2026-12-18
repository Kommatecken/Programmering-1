while True:
    gissa=input("Gissa på ett heltal mellan 1-100")
    if gissa=="Quit":
        print("Spelet är avslutat")
        break
    elif gissa=="100":
        print("Grattis du gissade rätt!\nSpelet är nu avslutat")
        break
    elif gissa!=100:
        print("Försök igen\nOm du vill avsluta skriv: Quit")