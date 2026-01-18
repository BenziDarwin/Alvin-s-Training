## Strings
## Strings are list chars(primitive type on most lover level languages)
## Represented in "" or ''
name = "Ssali Benjamin"
job = 'Software Engineer'
age = 23

## Join two strings
# 1. String concantenation
full_string = "Hi, I am " + name + " My age is " + str(age)

# 2. The format key
full_string = f"Hi, I am {name}. My age is {age}"

print(full_string)


## Integers & Floats
age = 23
print(type(age))

weight = 65.23
print(type(weight))

## All math operations apply

# Addition
print(age + weight)

# Subtraction
print(age - weight)

# Multiplication
print(age * weight)

# Division
print(age / weight)

# Modulus
print(weight % age)

# Boolean 
# True = 1 or False normally represented as 0

print(bool(0))

# Composite datatypes

## Lists & Tuples
## list and tuple indexes start from 0 to n (n is 2**128)
## Tuples values once defined are immutable(Cannot be changed)

arr = [1,True,3.4,4,"New"]
tup = (1,True,3.4,4,"New")

# Accessing values in an list and a tuple is the same
print(arr[0])
print(tup[2])

arr[2] = False
print(arr)

# Can't work
# tup[1] = False


# Dictionaries
# This is a non linear way of storying data
# Data is stored in key and value pairs {key:value}

me = {"name":"Ssali Benjamin", "age":23, "job":"Eng"}
print(me["name"])


## Complete Example

fruits = [
    {"name":"Mango", "quantity":12, "price":3000.0},
    {"name":"Orange", "quantity":10, "price":"2500.0"},
    {"name":"Apple", "quantity":15, "price":4000.0},
    {"name":"Banana", "quantity":20, "price":1500.0}
]

for fruit in fruits:
    print(f"{fruit['name']} is {fruit['quantity']} and costs {fruit['price']}")
    