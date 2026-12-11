import time
from functools import wraps


def execution_logger(func):
    @wraps(func)
    def wrapper():
        print("Execution Started")
        func()
        print("Execution Completed")
    return wrapper
@execution_logger
def greet():
    print("Hello coder")
greet()

def function_logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Calculating...")
        result = func(*args, **kwargs)
        return result
    return wrapper

@function_logger
def calculate_total(a, b):
    return a + b
print(calculate_total(10, 20))

@function_logger
def multiply(a, b):
    return a*b
print(multiply(2,4))

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Execution time: {end - start:.6f} seconds")
        return result
    return wrapper

@measure_time
def calculate_time():
    return sum(range(1, 100000))
print(calculate_time())
print(calculate_time.__name__)