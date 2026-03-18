vehicle = input ("enter vechile type (motorcycle/car/bus): "). lower()
hours = float (input("Enter parking hours: "))

if vehicle == "motorcycle":
    first_hour = 1
    addtional_rate = 0.5
elif vehicle == "car":
    first_hour = 2
    addtional_rate = 1
elif vehicle == "bus":
    first_hour = 3
    addtional_rate = 2
else:
    print ("Invalid vechile type").exit()

if hours <= 1:
    fee = first_hour
else:
    fee = first_hour + (hours-1) * addtional_rate 

print ("Parking fee: $",fee)