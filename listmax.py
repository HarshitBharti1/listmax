#03-listmax.py

print("Welcome to listmax.py")
print("How this project works is that you have to compare all the numbers given in the table. You need to figure out the biggest number")

def list_max(lst):
    if len(lst) == 1:
        return lst[0]
    rest = list_max(lst[1:])
    return lst[0] if lst[0] > rest else rest

input("Recursive max - compare head to max of tail. press enter")
print("list_max([3, 7, 2]) =", list_max([3, 7, 2]))
print("list_max([8, 3, 6]) =", list_max([8, 3, 6]))
print("list_max([14, 9, 4]) =", list_max([14, 9, 4]))

n = int(input("Enter a number (try 6 or 15): "))
lst = [n, 4, 3, 2]
guess = input("What is the largest in" + str(lst) + "?")
input("list_max compares head to the max of tail at each step. press enter")
print("largest:", list_max(lst), "your guess:", guess)