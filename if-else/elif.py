print("Welcome to rollercosater ride.")

height = float(input("enter your height : "))

if height >= 3:
    print("You can ride.")
    age = int(input("Enter your age: "))
    if age <= 12:
        print("you need to pay 150 rs. ")
        
    elif age <= 18:
        print("you need to pay 250 rs.")
        
    else:
        print("you need to pay 500 rs.")
        
    print("enjoy the ride.")
        
else:
    print("sorry ! You cannot ride .")
    
    
    
    