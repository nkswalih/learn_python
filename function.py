def name(n):
    print(n)

name("swalih")

def wel(n):
    print(f"hello {n}")

wel("Machu")

def sum(a,b):
    return a+b

print(sum(10,6))

def greet(name, age):
    print(name,age)
greet(age=18,name="swalih")

def hel(name="Guest"):
    print(name)

hel()

def add(*args):
    print(args)

add(1,2,3,4,5) #args is a tuple.

def key(**kwargs):
    print(kwargs)

key(name="swalih", age=25, city="tirur") #kwargs is a dictionary.

def func(positional, *args, defualt=10, **kwargs): 
    pass

func()

# Positional

# *args

# Default

# **kwargs