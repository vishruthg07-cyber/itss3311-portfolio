# LEVEL 1: SYNTAX ERRORS (10 XP each)
# These will not run at all. Python stops at the first error it finds.
# Fix one, run again, and Python will show you the next one.

# Problem 1: Missing closing quotation, syntax
print("Hello World")

# Problem 7: print statement was not indented, syntax
def greet():
    print("Hello!")
greet()  # should print Hello!

# Problem 12: Advanced Syntax Error , no closing parantheis, syntax
def calculate_area(radius):
    area = 3.14 * radius ** 2
    return area
print(calculate_area(5))  # should print 78.5

# Problem 15: all part of if statement needs to be indented within function, syntax
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))  # should print 120


# LEVEL 2: RUNTIME ERRORS (20 XP each)
# These start to run, then crash. Fix the crash, run again, and the next one
# will show up. Read the LAST line of the error message first.

# Problem 3: index is out of range , runtime
my_list = [1, 2, 3]
print(my_list[2])

# Problem 4: tyoe error, cant add until concantantion
num = 5
result = str(num) + "10"
print(result)
# Problem 5: variable undefined 
variable = 5
print(variable)

# Problem 6: can not append to a string thats not a tuple
my_string = ("hello")
my_string = my_string + "!"
print(my_string)

# Problem 8: cant give integer value to letters
num = int("123")

# Problem 9: divde by 0 error, can not divde number by 0 
result = 0/ 10

# Problem 10: the file does not exist, so use try to test if it is not there 
try:
    with open('non_existent_file.txt', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("File not found.")
    content = None
# Problem 14: input 123 is a integer not a str so it must be concatnated 
def concatenate_strings(str1, str2):
    return str1 + str2

result = concatenate_strings("Hello", str(123))
print(result)

# LEVEL 3: LOGIC ERRORS (30 XP each)
# These do NOT crash, but the answer is wrong. You have to check the result.
# Problem 11 never ends. Press Ctrl+C in the terminal to stop it.

# Problem 2: in return statement it should add not subtract 
def add(a, b):
    return a + b
print(add(2, 3))  # should print 5
print()
# Problem 11: will be a never ending loop if n does not decreses in value as it loops
def countdown(n):
    while n > 0:
        print(n)
        n -= 1
countdown(5)  # should print 5 4 3 2 1 and stop
print()
# Problem 13: Complex Logical Error, comparaison is backwords it would run if number is greater then max_num 
def find_max(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num
print(find_max([1, 3, 2, 5, 4]))  # should print 5
