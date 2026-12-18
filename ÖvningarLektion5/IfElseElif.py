"""
# Vad gör programmet?
ålder=int(input("Skriv din ålder:"))
if ålder<15:
    print("Du får inte köra moped.")
else:
    print("Du får köra moped")
"""
 # Exempel med vikt: för att få med decimaler i intervallet har jag skrivit 40-60 ist för 41-60.
vikt=float(input("Hur myvket väger patienten? Svara i Kg."))
if vikt<20:
    print("Patienten ska ges 500mg per dag.")
elif 20<= vikt <=40:
    print("Patient ska ges 750mg per dag.")
elif 40<= vikt <=60:
    print("Patient ska ges 1000mg per dag.")
else:
    print("Patient ska ges 1500mg per dag.")


