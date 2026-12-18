"""
# Marko och Samir försöker hitta vad som är felet i det här programmet:
svar float(input("Vad är produkten av 12 och 14?"))
    if svar=156:
        print("Rätt.")
else:
    print("Fel")

# Problem löst:
svar=int(input("Vad är produkten av 12 och 13?"))
if svar==156:
    print("Rätt.")
else:
    print("Fel.")
"""
poäng = int(input("Ange dina poäng i kursen: "))
if poäng < 50:
    print("Ej godkänd")
    print("Tyvärr klarade du inte kursen.")
elif poäng <= 59:
    print("Ditt betyg är: E")
    print("Hoppas du är nöjd med ditt betyg!")
elif poäng <= 69:
    print("Ditt betyg är: D")
    print("Hoppas du är nöjd med ditt betyg!")
elif poäng <= 79:
    print("Ditt betyg är: C")
    print("Hoppas du är nöjd med ditt betyg!")
elif poäng <= 89:
    print("Ditt betyg är: B")
    print("Hoppas du är nöjd med ditt betyg!")
else:
    print("Ditt betyg är: A")
    print("Hoppas du är nöjd med ditt betyg!")