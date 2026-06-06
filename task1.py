from sympy import isprime

numbers = list(range(1, 101))
output = []

for n in reversed(numbers):
    if isprime(n):
        continue
    elif n % 15 == 0:
        output.append("FooBar")
    elif n % 3 == 0:
        output.append("Foo")
    elif n % 5 == 0:
        output.append("Bar")
    else:
        output.append(str(n))

print(", ".join(output))
