print("Welcome to pizza place.")

size = input("Enter the size of pizza you want (S / M / L): ")
bill = 0

if size == 'S' or size == 's':
    bill += 100
    print("Small pizza price is 100 rs.")

elif size == 'M' or size == 'm':
    bill += 200
    print("Medium pizza price is 200 rs.")

elif size == 'L' or size == 'l':
    bill += 300
    print("Large pizza price is 300 rs.")

add_pepperoni = input("Do you want pepperoni in your pizza? (Y / N): ")

if add_pepperoni == 'Y' or add_pepperoni == 'y':
    if size == 'S' or size == 's':
        bill += 30
    else:
        bill += 50

add_cheese = input("Do you want extra cheese? (Y / N): ")

if add_cheese == 'Y' or add_cheese == 'y':
    bill += 20

print(f"Your final bill is {bill} rs.")