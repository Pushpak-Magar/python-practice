your_name = input("enter your name : ").lower()
partner_name = input("enter your partner's name : ").lower()

combined = your_name + partner_name
lower_combined  = combined.lower()


t = lower_combined.count('t')
r = lower_combined.count('r')
u = lower_combined.count('u')
e = lower_combined.count('e')
true = t + r + u + e

l = lower_combined.count('l')
o = lower_combined.count('o')
v = lower_combined.count('v')
e = lower_combined.count('e')
love = l + o + v + e

love_score  = int(str(true) + str(love))

if love_score < 10 or love_score > 90:
    print(f"your score is {love_score} you go like coke and mentos together.")
    
elif love_score >= 40 or love_score <= 50 :
    print(f"your love score is {love_score} and you are alright together.")
    
else:
    print(f"your love score is {love_score}")
     
    



    