# Exercise 1: Create a @timer decorator
import time

def timer(func):
    """
    Implement a decorator that measures and prints
    the time a function takes to execute.
    """
    pass

@timer
def slow_function():
    time.sleep(1)
    print("Function complete")

if __name__ == "__main__":
    slow_function()
