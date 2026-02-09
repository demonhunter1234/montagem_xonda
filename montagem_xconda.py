age = int(input("Enter ur age (this is to see if ur eligible): "))

if age >= 10:
    if age <= 20:
        print("You are eligible, and so you are allowed to enter!!!!!:)")
    else:
        print("Not eligible (and so u are not allowed): Age is above 20 :(")
else:
    print("Not eligible (and so u are not allowed): Age is below 10 :(")