oneYear=365
hours=24
minutes=60
seconds=60
births=22525717

#Seconds in a single day
print ("There is",seconds*minutes*hours,"seconds in a single day")

#seconds in a year
print ("There is",oneYear*hours*minutes*seconds, "seconds in a year")

#Seconds in 5 years
print ("there is",oneYear*hours*minutes*seconds*5,"seconds in 5 years")

#Five years in seconds divided by 7 seconds
print ("Five years in seconds divided by 7 =", round(5*oneYear*hours*minutes*seconds/7,))

#Births
print ("If there was a birth every 7 seconds, there would be:",births,"births")

