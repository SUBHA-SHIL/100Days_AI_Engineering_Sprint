# CLOSURES - A closure occures when an inner funcion remember variables from its enclosing function, even after the outer function has finished executing

def outer_func():
    message = "Hello, I am a Closure"
    def inner_func():
        print(message)
    return inner_func

func = outer_func()
func()

# DECORATOR
def my_decorator(func):
    def wrapper():
        print("Function Started.")
        func()
        print("Function Ended")
    return wrapper

def create_user():
    print("Creating user")
create_user = my_decorator(create_user)

create_user()

# Using @ - decorator syntax
def myUpdated_decorator(func):
    def wrapper():
        print("Something before the function")
        func()
        print("Something after the function")
    return wrapper

@myUpdated_decorator # user_profile = myUpdated_decorator(user_profile)
def user_profile():
    print("Name: Subha")
user_profile()

# When wrapper accepts arguemets- the traditional way of accepting arguements will fail as wrapper() doesnot accept arguements
# We need to use *args (accept any number of positional arguement) and **kwargs (accept any number of keyword arguement)

def new_decorator(fundt):
    def wrapper(*args, **kwargs):
        print("Started")
        result = fundt(*args, **kwargs)
        print("Ended")
        return result
    return wrapper

@new_decorator
def hello_func(name: str) -> None:
    print(f"Hello {name}")
hello_func("Subha")

@new_decorator
def add_nums(a: float, b: float) -> float:
    return a + b
print(add_nums(23, 45))

# DECORATORS can change a function's metadata, such as its name and documentation. So python provides functools.wraps to preserve this information
from functools import wraps


def anew_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("A new Function started")
        result = func(*args, **kwargs)
        print('A new function ended')
        return result
    return wrapper

@anew_decorator
def calculate_total(a, b, c):
    """Calculates the sum of two numbers"""
    return a+b+c
print(calculate_total(10, 20, 60))
print(calculate_total.__name__)
print(calculate_total.__doc__)