# -*- coding: cp1251 -*-

# Task 1
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number: "))

max_num = max(a, b, c)
min_num = min(a, b, c)
diff = max_num - min_num

print("Maximum:", max_num)
print("Minimum:", min_num)
print("Difference:", diff)

# Task 2
text = input("Enter a sentence: ").lower()
vowels_set = "aeiouаеєиіїоуюя"
vowels = sum(1 for ch in text if ch in vowels_set)
consonants = sum(1 for ch in text if ch.isalpha() and ch not in vowels_set)

print("Vowels:", vowels)
print("Consonants:", consonants)

# Task 3
n = int(input("Enter a number: "))
if n % 2 == 0 and n % 5 == 0:
    print("Yes")
else:
    print("No")

# Task 4
N = int(input("Enter number N: "))
f = 1
for i in range(1, N + 1):
    f *= i
print("Factorial:", f)

# Task 5
even = 0
odd = 0

while True:
    x = int(input("Enter a number (0 to stop): "))
    if x == 0:
        break
    if x % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)
