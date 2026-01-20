try:
    x = 10/0
except ZeroDivisionError:
    print("Cannot divide by Zero")

num = 10/2
print(num)

try:
    n = int("10")
except ValueError:
    print("invalid conversion")
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("result:",n)
finally:
    print("Program ended")