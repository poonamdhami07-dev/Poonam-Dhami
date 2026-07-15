# Recursion
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)#same function can be written inside that function itself, this is called recursion
print(factorial(5))


#Fibonacci sequence
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(15)