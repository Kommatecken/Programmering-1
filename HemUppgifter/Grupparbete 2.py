bitar=8
kaka="Äppelpaj"
Kaka="Äppelpajen"     
Paj = "Äppelpajen"
print("Hej och välkommen! Det är dags att baka en",kaka,"Hoppas den smakar")
while True:
    Personer=int(input("Hur många ska äta?"))
    if Personer<=8:
        print(Paj,"räcker,alla får",round(bitar/Personer,1),"bitar var")
        ingridienser=input("Börja med att ta fram:\n4stÄpplen\n100gram Smör\n1dl Socker\n2dl Havregryn\n2.5dl Mjöl\n1.5tsk Kanel\n1.5-2tsk Kardemumma\nHar du tagit fram alla ingridienser? ja/nej")
        if ingridienser=="ja":
            print("Börja med att sätta ugnen på 200grader")
        elif ingridienser=="nej":
              print("Då kan du inte baka en kaka tyvärr")
        """else:
            print("Då kan du inte baka en kaka tyvärr")
            """
        Ugnen=input("Är ugnen 200 grader? ja/nej")
        if Ugnen=="ja":
            print("Här kommer receptet:")
            print ("Börja med att bryta smöret i små bitar och tillsätt sedan dom torra ingridienserna. Förvara sedan degen svalt")
        else:
            print("Du måste sätta ugnen på 200c")    
        Redo=input("Är du redo för nästa steg?Svara ja")
        if Redo=="ja":
            print("Här kommer nästa steg")
        print("1.Skala och kärna ur äpplena och skiva dom ca 2mm i tjocklek och ta fram degen\n3Lägg ett tunt lager deg i botten på en form")
        print("4.Lägg sen ett lager med äpplen och strö lite socker och kanel över, smula resten av degen på ovansidan och tillsätt Kardemumman ovanpå")
        är_du_klar=input("Har du gjort klart alla steg ovan? svara ja")
        if är_du_klar=="ja":
            print("Perfekt! Placera kaka i mitten av ugnen i ca 30-35minuter, ta sedan fram och låt svalna några minuter")
            print("TIPS! För bästa upplevelse avnjut med kall vaniljsås eller vaniljglass")
    else:
        print (Paj,"kommer tyvärr inte räcka till alla")
    break