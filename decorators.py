def square(func):
    def wrapper(a,b):
        result = func(a,b)
        print(result * result)
    return wrapper
@square
def sum(a,b):
    return a+b

sum(5,2)
def square(func):
    print("testx")
    func()
@square
def sum():
    print("my")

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