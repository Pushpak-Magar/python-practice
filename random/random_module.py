#random generates psuedo random numbers.

import random

#functions
# randint(a,b)  a <= x <=b
# randrange()  a <= x < b
#random() generates a floating point number. 0.0 <= x < 1.0

a = random.randint(1,4)
print(a)

b= random.randrange(1,20)
print(b)

r =  random.random()
print(r)

u = random.uniform(1,5)
print(u)

li = [21,2,0,11,45]
rli = random.choice(li)
print(rli)
random.shuffle(li)
print(li)








