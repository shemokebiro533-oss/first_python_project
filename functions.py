def my_function():
    print("This is my first function")
my_function()
my_function()
my_function()

# function with parameters
def students(name,age,gender):
    print(f"Student name is {name}")
    print(f"Student age is {age}")
    print(f"Student gender is {gender}")
students('Erick',22,"M")
students('Abigail',22,"F")

#function with return values
def add_numbers(a,b):
    return a+b
result = add_numbers(10,20)
print(result)