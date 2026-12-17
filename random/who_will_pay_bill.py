import random
friends_list = input(" enter everybody's name separated by comma : " ).split()

print(friends_list)

payer = random.choice(friends_list)

print(f"{payer} will pay the bill.")


