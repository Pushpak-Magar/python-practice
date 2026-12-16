#functions on the list.

numbers = [1,10,-1,17,0,10] #list can have repeated elements.
names = ['pushpak', 'veeru','rusa']

mix_list = [10,'jenny', True,30.2] #list can have multiple data types

print(mix_list)
print(numbers[2])#index of the list containing a value.
print(numbers[-2])#negative indexing reads from backwards.

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

print(max(numbers))

numbers.append(26)
print(numbers)


