# Q9. Even and Odd Values
# Given numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}, use items() to print the keys with even values and the keys with odd values separately.

numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

print("even")
for i,j in numbers.items():
    if j%2==0:
        print(i)

print()

print("odd")
for i,j in numbers.items():
    if j%2!=0:
        print(i)