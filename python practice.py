print("Hello world \n" * 3)

name = input("what is your name ? : ")
print("hello" + " " +  name)

p1 = 'steve'
print("hello" , len(p1))

def count_string(my_string):
    count = 0
    
    for char in my_string:
        count += 1
    
    return count

text = "hello world"
print(count_string(text))


username = input("enter the name : ")
length = len(username)
print(length)



