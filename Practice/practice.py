# char = "hello"
# dec = {}

# for i in char:
#     if i in dec:
#         dec[i] += 1
#     else:
#         dec[i] = 1
# print(dec)

# def reverse(my_list):
#     left_index = 0
#     right_index = len(my_list) - 1

#     while left_index < right_index:
#         my_list[left_index],my_list[right_index] = my_list[right_index],my_list[left_index]

#         left_index += 1
#         right_index -= 1

#     return my_list

# my_list = [1,2,3,4,5,6]
# print(reverse(my_list))

# l = [1,2,3,4,4,5,5,1,2,3,4,2]
# c = tuple(l)
# e = list(c)
# print(e)

# s = "hello"
# dici = {}

# for i in s:
#     if i in dici:
#         dici[i] += 1
#     else:
#         dici[i] = 1
# print(dici)

# s = "hello"
# res = ""
# sett = set()

# for i in s:
#     if i not in sett:
#         res += i
#         sett.add(i)
# print(res)

# s = "hello"

# print(s[::-1])

# def num(n):
#     if n >= 1:
#         print("Postive")
#     elif n < 0:
#         print("Negative")
#     else:
#         print("Zero")
# num(-1)

# def sum(*args):
#     s = 0
#     for i in args:
#         s += i
#     return s
# print(sum(9,2))

from functools import reduce

# ls = [1,2,3,4,5,6]
# s = list(map(lambda x: x*x,ls))
# print(s)
# f = list(filter(lambda a: a % 2 == 0, ls))
# print(f)
# r = reduce(lambda a,b: a+b, ls)
# print(r)
# sort = sorted(ls, key=lambda x: abs(x), reverse=True)
# print(sort)

# def fact(x):
#     if x == 1:return 1
#     return x * fact(x - 1)

# print(fact(7))

# try:
#     n = 10 / 0
# except ZeroDivisionError:
#     print("Zero is not divisible by zero")
# else:
#     print("Result", n)
# finally:
#     print("program ended")

# def outer():
#     num = 10
#     def inner(m):
#         n = num + m
#         return n
#     return inner

# clos = outer() 
# print(clos(6))

def end(func):
    def wrap():
        print("Function started")
        func()
        print("Function Ended")
    return wrap
@end
def start():
  print("another one")  

start()