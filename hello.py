#Python Introduction ->
#Python is a High Level, Interpreted, object Oriented Programming Language 
# with easy syntax, dynamic typing and large library used for web development, 
# data science, AI, automation, and more.


print("Hello world")

#Python Indentation
if(5 > 2):
    print("five is grater than two!") #Indentation refers to the spaces at the beginning of a code line. instead of {} its used mainly functions, loops, conditionals

#without space ->
if(2 > 9):
    print("no two is smaller than 9!") #IndentationError: expected an indented block after 'if' statement on line 1


#Variable declaration

#1. Numeric Types
#number 
# Python integers have no size limit.
num = 12
#float
flt = 9.3
#complex number
complex = 3 + 7j


#2. string type
str = "hello"
print(str[0]) # 'h'
# -Immutable
# -Indexed
# -Supports slicing


#3. boolean Type 
# use Capital letter on first
boolenA = True
boolenB = False
# Subclass of int
# True == 1, False == 0


#4. list type
#-> Used to store ordered, mutable collection.
nums = [2,4,6,8]
# ✔ Allows duplicates
# ✔ Index-based
# ✔ Mutable


#5. Tuple type
# -> Used to store ordered, immutable collection.
t = (2,3,4)
# ✔ Faster than lists
# ✔ Used for fixed data



#6. Set
# ->Used to store unordered, unique elements.
s = {3,2,1,2}
# ✔ No duplicates
# ✔ Fast lookup
# 📌 Cannot access by index.

# 7. Dictionary (dict) like object
# Stores data as key–value pairs.
user = {"name":"swalih", "age":18}
# ✔ Keys must be immutable
# ✔ Fast lookups


# 8. NoneType
# -> Represents absence of value.
x = None
# Default return values
# Empty variables




#variable assigning
a = b = c = 10 #multiple assign in one datatype
print(a)
print(b) # } 10
print(c)

#multiple data assign multiple variable in only one line
d,f,g = "tomo","bana","coco" #single line


#type casting
x = int(1.8)
y = float(9.88)
z = str("hello  my buddy")
z2 = str(3)

#check which type of datatype
print(type(str))
print(isinstance(y))

#delete variable
del z
print(z) #NameError: name 'z' is not defined



#Operators
#arithmatic Operator

n1 = 20 / 3 #divide
n1 = 20 // 3 #floor divider
n1 = 42 % 2 #Modulus
n2 = 3 * 2 #multiple
n2 = 5 ** 3 #exponention means 10 x 10 x 10 x 10 
n2 = 10 - 2
n2 = 7 + 8

#

#type of variable declaration

#Local Variable 
# means function inside a variable 
def show():
    x = 10  # local variable Accessible only inside the function
    print(x)

#Global Variables
#-> Variables declared outside all functions.
x = 20 # global variable
def show():
    print(x) #Accessible inside and outside functions

#Nonlocal Variables
# -> Variables used in nested functions.
def outer():
    x = 120
    def inner():
        nonlocal x #To modify variable from outer function but not global.
        x = 20
    inner()
    print(x)