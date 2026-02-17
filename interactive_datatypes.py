#integers
age = 25
score = -10

print("TEST")
#floats
price = 19.99
temperature = -5.5
pi = 3.14159

#basic math
# Addition and subtraction
total = 10 + 5     # 15
change = 20 - 7    # 13

# Multiplication and division
area = 6 * 4       # 24
half = 10 / 2      # 5.0 (always returns float)

# Powers
squared = 5 ** 2   # 25
cubed = 2 ** 3     # 8


#division
# Regular division (always float)
result = 10 / 3    # 3.333...
# Even when dividing evenly
result = 10 / 2
print(result)       # 5.0 (not 5)
print(type(result)) # <class 'float'>

# Use // for integer result
result = 10 // 2    # 5
print(result)       # 5.0 (not 5)
print(type(result)) # <class 'float'>
# Integer division (rounds down)
result = 10 // 3   # 3

# Wrong
million = 1,000,000  # Creates a tuple, not a number!

# Right
million = 1000000    # Hard to read
million = 1_000_000  # Python style

print(million)


# Single quotes
first = 'Python'

# Double quotes  
second = "Python"

# Triple quotes for multiple lines
paragraph = """This is
a multi-line
string"""

print(paragraph)

first_name = "John"
last_name = "Doe"

# Concatenation
full_name = first_name + " " + last_name
print(full_name)  # John Doe

# Repetition
stars = "*" * 5
print(stars)  # *****

message = "Hello"
print(len(message))  # 5

empty = ""
print(len(empty))    # 0

age = 25
message = "I am " + str(age) + " years old"
print(message)  # I am 25 years old

# Or use f-strings (we'll learn more later)
message = f"I am {age} years old"

# Wrong
result = "Age: " + 25  # TypeError!

# Right - convert number first
result = "Age: " + str(25)

# Direct assignment
is_ready = True

# From comparisons
age = 18
can_vote = age >= 18  # True

score = 75
passed = score > 60   # True

age = 25

# Equality
print(age == 25)     # True - equals
print(age != 30)     # True - not equals

# Greater/Less than
print(age > 20)      # True - greater than
print(age < 30)      # True - less than
print(age >= 25)     # True - greater or equal
print(age <= 25)     # True - less or equal

# Wrong
# is_ready = true   # NameError!
# is_done = TRUE    # NameError!

# Right
is_ready = True
is_done = False