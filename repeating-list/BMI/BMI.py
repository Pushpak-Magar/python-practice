
# Open the file
with open("repeating-list/BMI/members.txt", "r") as file:
    lines = file.readlines()
# BMI = 0
# "durgadas 1.3 70" -0
# "Pushpak 1.4 45" - 1
for line in lines:
    print(f"line {line}")
    # Remove extra spaces/newlines and split by comma 
    name, height, weight  = line.strip().split(" ")
    
    weight = float(weight)
    height = float(height)


    BMI = weight / (height ** 2)
    print(f"BMI is {BMI}")
    print(f"BMI of {name} is: {BMI:.2f}")  

    # if BMI < 18.5:
    #     print("Category: Underweight")
    # elif 18.5 <= BMI < 24.9:
    #     print("Category: Normal weight")
    # elif 25 <= BMI < 29.9:
    #     print("Category: Overweight")
    # else:
    #     print("Category: Obese")

    match BMI:
        case 18.5:
             print("Category: Underweight")

        case 2:
            18.5 <= 24.9
            print("Category: Normal weight")

        case 3:
            25 <= 29.9
            print("Category: Overweight")

        case _:
            print("Category: Obese")



def name():
    return "Pushpak"

actualFname = name()

print({actualFname})

