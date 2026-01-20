def numbers(n):
    if n == 0:
        return
    print(n)
    numbers(n - 1)

numbers(5)

def fact(n):
    if n == 1:
        return 1
    return n * fact(n - 1)

print(fact(5))