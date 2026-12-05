def function_name():
    print("This is function example")
function_name()

# Valid function names 
# calculate_sum(), _private_function(), myFunction2()


# Parameters
def function_with_parameter(name): # Parameter
    print(f"Name is {name}")

function_with_parameter("Jeevan Chandra Tiwari") # Positional Arguments
function_with_parameter(name = "Jeevan Chandra Tiwari") # Keyword Arguments 


# default parameter value 
def default_parameter(index = 0):
    marks = [20, 30, 50, 70]
    return marks[index]

default_parameter()
default_parameter(index = 1)

# Positional only argument 
def position_argument_function(name, /):
    print("Position argument only")

# position_argument_function(name = "Jeevan") # Will give error as we told compiler

# Keyword arguments only 
def keyword_argument_function(*, name):
    print("Keyword argument only")

# keyword_argument_function("Jeevan Tiwari")

def combining_both_function(rest,/,*, name, age,  marks):
    print("Mixing of parameters")


# Python *args and **kwargs 
# *args is for positional parameters

def positional_function(*marks):
    print(marks)

marks = [30, 50, 50]
positional_function(*marks)


def keyword_function(**employee):
    print(employee)

keyword_function(name = "Jeevan", age = 30)

employee = {
    "name": "XYZ",
    "marks": [30, 40 ,30]
}

keyword_function(**employee)