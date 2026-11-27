vehical = input("enter vehival type :")
hrs = float(input("enter parkinf hrs : "))

if vehical == "two-wheeler":
    fee = hrs * 20
elif vehical == "four-wheeler":
    fee = hrs * 50 
elif vehical == "heavy":
    fee = hrs * 100
elif vehical == "cycle":
    fee = hrs * 10    
else: 
    fee = -1

if fee >= 0:
    print("vehical type :",vehical)
    print("parking hours :",hrs)
    print("parking fee :",fee)
else:
    print("invalid input..!!")                    