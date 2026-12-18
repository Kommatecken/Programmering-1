# Lista
cars=["Ford","Volvo","BMW"]
print (cars)
print("____________________________________")
# Refererar till elementets index nummer.
cars=["Ford","Volvo","BMW"]
print(cars[0])
print("____________________________________")

# Använd Len() metoden för att retunera antalet av element i en lista.
cars= ["Ford","Volvo","BMW"]
print (len(cars))
print("____________________________________")

# For loop med lista
cars=["Ford","Volvo","BMW"]
for x in cars:
    print(x)
print("____________________________________") 
# Append () Lägga till ett element som inte finns i listan
cars=["Ford","volvo","BMW"]
cars.append("Honda")
print(cars)
print("____________________________________")
# Insert () lägger till element på valt index nummer
cars=["Ford","Volvo","BMW"]
cars.insert(1,"Volkswagen")
print (cars)
print("____________________________________")
# Tar bort ett element ur listan genom att ange elementets index placering
cars=["Ford","Volvo","BMW"]
cars.pop(1)
print(cars)
print("____________________________________")
# Remove () Tar bort valt elemnt ur listan
cars=["Ford","Volvo","BMW"]
cars.remove("Volvo")
print(cars)
print("____________________________________")
# Ändra ett elemnt i en lista.
cars=["Ford","Volvo","BMW"]
cars[0]="Mercedes"
cars[2]="Toyota"
print (cars)
print("____________________________________")
# Tar bort element i vald lista
cars=["Ford","Volvo","BMW"]
cars.clear()
print (cars)
print("____________________________________")
