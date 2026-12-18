while True:
    print("1.Säg Hej!")
    print("2.Skriv Avsluta")
    val=int(input("Välj ett alternativ:"))
    if val==1:
        print("Hej")
    elif val==2:
        print("Avslutar")
        break
    else:
        print("Ogiltigt val")
        