#docstring is writr below the function to describe what the function does and how to use it. It is a good practice to include docstrings in your functions to provide documentation for other developers who may use your code.
def square(x):
    """
    Calculate the square of a number.

    Parameters:
    x (int or float): The number to be squared.

    Returns:
    int or float: The square of the input number.
    """
    print(x * x)
square(5)
#print the docstring of the square function
#without calling the function, we can access the docstring using the __doc__ attribute of the function. This allows us to view the documentation for the function without executing it.
print(square.__doc__)
