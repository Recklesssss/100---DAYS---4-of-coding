import random

name_string = input("give me everybody's names, separated by a comma ")

names = name_string.split(',')

random_num = random.randint(0,len(names)-1)

print(f"the one who will pay is {names[random_num]}")