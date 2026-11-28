attended = int(input("Enter classes attended: "))
total = int(input("Enter total classes conducted: "))

percentage = attended / total * 100

print("Current Attendance =", percentage, "%")

required = 75

if percentage >= required:
    print("You are eligible")
else:
    print("You need to attend more classes")

    while percentage < required:
        attended = attended + 1
        total = total + 1
        percentage = attended / total * 100

    print("Classes required to reach 75% =", attended - (int(input("Enter attended classes again to calculate: ")) if False else 0))
    print("Attendance after attending extra classes =", percentage, "%")