
score = 100

# CORRECT - consistent 4 spaces
if score > 90:
    print("A grade")
    if score == 100:
        print("Perfect!")

# WRONG - mixing spaces
if score > 90:
    print("A grade")    # 2 spaces
if score == 100:  # 4 spaces
    print("Perfect!")  # 6 spaces


has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")

for i in range(5):
    print("Hello!")

# Print numbers 0 through 4
for i in range(5):
    print(i)


# Count from 1 to 5
for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# Count by 2s
for i in range(0, 10, 2):
    print(i)

name = "Python"
for letter in name:
    print(letter)

colors = ["red", "blue", "green"]
for color in colors:
    print(f"I like {color}")
# Output:
# P
# y
# t
# h
# o
# n

def greet(name):
    if name:
        print(f"Hello, {name}!")
    else:
        print("Hello!")


def multiif():
    score = 85
    if score >= 90:
        print("A - Excellent!")
    elif score >= 80:
        print("B - Good job!")
    elif score >= 70:
        print("C - Keep it up!")
    else:
        print("F - Need improvement")

def multicondition():
    age = 25
    has_license = True
    weekend
    # Both must be True
    if age >= 18 and has_license:
        print("You can drive!")

    # # At least one must be True
    # if weekend or holiday:
    #     print("No work today!")

    # # Reverse the condition
    # if not raining:
    #     print("Let's go outside!")
# Wrong - only goes to 4
for i in range(5):
    print(f"Item {i}")  # 0, 1, 2, 3, 4

# Right - if you want 1-5
for i in range(1, 6):
    print(f"Item {i}")  # 1, 2, 3, 4, 5



count = 0
while count < 5:
    print(f"Count is {count}")
    count = count + 1  # Increase count by 1