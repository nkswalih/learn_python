# def outer_number():
#     numbers = [];
#     def inner_num(n):
#         numbers.append(n)
#         print(numbers)
#     return inner_num

# num = outer_number()
# num(3)
# num(7)
# num(6)

def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

f = outer()
print(f())