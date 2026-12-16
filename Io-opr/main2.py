# Write a program that gets the user's age as input.

# The program will output (print) the number of missing years till 120 (in a specific format, shown below).

# For example, for input 25, the expected output is "95 years till 120".

age = int(input())

print(f"{120 - age } years till 120 .")



# Write a program that gets an input from the user, a number, 1 or 0.

# The program will output "T" if the input is 1 and "F" otherwise.
num = int(input())

if num == 1:
    print("T")

else:
    print("F")