# Basic Calculator

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b if b != 0 else "Error: Divide by zero"

# Example
print("Add:", add(10, 5))
print("Subtract:", sub(10, 5))
print("Multiply:", mul(10, 5))
print("Divide:", div(10, 5))
