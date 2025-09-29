
# Assignment Review Codes

import math

# Question 1: Strings and I/O 

print("\n--- Question 1: Strings and I/O ---")

first_name = input("Enter your first name: ")
age = input("Enter your age: ")

message = f"Hello {first_name}, you are {age} years old"
print((message + "\n") * 3)


# Question 2: Comparison and Control Flow (10 Marks)
print("\n--- Question 2: Comparison and Control Flow ---")

num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

if num1 > num2:
    print(f"{num1} is greater than {num2}")
elif num2 > num1:
    print(f"{num2} is greater than {num1}")
else:
    print("Both numbers are equal")

if num1 % 2 == 0 and num2 % 2 == 0:
    print("Both are even")
else:
    print("At least one is odd")



# Question 3: Loops and Lists (10 Marks)

print("\n--- Question 3: Loops and Lists ---")

def analyze_list(L):
    total = sum(L)
    maximum = max(L)
    minimum = min(L)
    return total, maximum, minimum

numbers = []
for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

result = analyze_list(numbers)
print(f"Sum = {result[0]}, Max = {result[1]}, Min = {result[2]}")



# Question 4: Functions and Abstraction (10 Marks)

print("\n--- Question 4: Functions and Abstraction ---")

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = [n for n in range(1, 51) if is_prime(n)]
print("Prime numbers between 1 and 50:")
print(primes)



# Question 5: Object-Oriented Programming (OOP) (5 Marks)

print("\n--- Question 5: Object-Oriented Programming ---")

class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

point1 = Coordinate(3, 4)
point2 = Coordinate(0, 0)

print(f"Distance between points = {point1.distance(point2)}")
