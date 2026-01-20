# def call(func):
#     def wrap(a,b):
#         func(a,b)
#         print(a*b)
#     return wrap

# @call
# def sum(a,b):
#     print(a+b)

# sum(20,30)

# a = 10
# flag = False

# if a == 0 or a == 1:
#     print(a,"number is not a prime")
# elif a > 1:
#     for i in range(2,a):
#         if ( a % i) == 0:
#             flag = True
#             break

# if flag:
#     print(a,"number is not prime")
# else:
#     print(a,"number is prime")

# a = [x for x in range(1,11) if x % 2 == 0]
# print(a)

# def ls(a):
#     c = [x for x in a if x % 2 == 0]
#     return c

# print(ls([1,2,3,4,5,6,7]))

# def dic(s):
#     c = {}
#     for i in s:
#         if i in c:
#             c[i] += 1
#         else:
#             c[i] = 1
#     return c

# print(dic("hello"))

# def reverse(my_list):
#     left_index = 0
#     right_index = len(my_list) - 1

#     while right_index > left_index:
#         my_list[left_index],my_list[right_index] = my_list[right_index],my_list[left_index]

#         left_index += 1
#         right_index -= 1
    
#     return my_list

# print(reverse([2,3,4,5,6,7,7]))

# def duplicate_remove(my_list):
#     res = []
#     s = set()
#     for i in my_list:
#         if i not in s:
#             res.append(i)
#             s.add(i)
#     return res

# print(duplicate_remove([1,2,3,4,4,5,5,6,7,7]))

# d = {"name":"swalih","age":18}

# for key,value in d.items():
#     print(key,value)


# s = "hello"
# print(s[::-1])

# def sum(*args):
#     c = 0
#     for i in args:
#         c += i
#     return c

# print(sum(1,2,3,4,5,6,100))

# m = list(map(lambda x: x*x, [a for a in range(1,11)]))

# print(m)

# def fact(n):
#     if n == 1 or n == 0:return 1
#     return n * fact(n - 1)

# print(fact(10))

# def out():
#     count = 0
#     def inner():
#         nonlocal count
#         count += 1
#         return count
#     return inner

# f = out()
# print(f())
# print(f())
# print(f())

