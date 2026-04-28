base = int(input("Base price :"))
demand = input ("Demand(high/low):")
weekend = input ("Weekend(high/low) :")

if demand == "high" and weekend == "yes":
    base = base * 1.3
elif demand ==  "high":
    base = base *1.2
elif weekend == "yes":
    base = base *1.1

print("Final price :", base) 