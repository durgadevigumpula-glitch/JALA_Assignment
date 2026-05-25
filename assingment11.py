# Function for arithmetic operations

def arithmetic(a, b):
    print("Addition =", a + b) # addition
    print("Subtraction =", a - b) # substraction
    print("Multiplication =", a * b) # multiply
    print("Division =", a / b) # division

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

arithmetic(a, b)


# Increment and Decrement


a += 1
print("After Increment:", a)

b -= 1
print("After Decrement:", b)


# Check two numbers equal or not



if a == b:
    print("Both numbers are equal")
else:
    print("Both numbers are not equal")




# Relational operators


print(a, "<", b, "=", a < b)
print(a, "<=", b, "=", a <= b)
print(a, ">", b, "=", a > b)
print(a, ">=", b, "=", a >= b)


# Find smaller and larger number



if a > b:
    print("Larger number =", a)
    print("Smaller number =", b)
else:
    print("Larger number =", b)
    print("Smaller number =", a)


