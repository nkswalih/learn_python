def gen(n):
    for i in range(1,n + 1):
        yield i

g = gen(5)

print(next(g))
print(next(g))

for num in gen(5):
    print(num)