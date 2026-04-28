speed = int(input("Speed :"))
repeated = (input("Repeated(yes/no)"))
if speed>100:
    if repeated == "yes":
        fine = 1000*2
    else:
        fine = 1000
elif speed >80:
    if repeated == "yes":
        fine = 500*2
    else:
        fine = 500
    print("Fine : ", fine)