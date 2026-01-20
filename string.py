str = "Python"

str[2] #t

#slicing
# str[start:stop:step]
print(str[1:4:2]) #yh
str[1:4]    # 'yth'
str[:3]     # 'Pyt'
str[2:]     # 'thon'
str[::2]    # 'Pto'
str[::-1]   # 'nohtyP'  # reverse string

# s = "hello"
# s[0] = "H"   # ❌ TypeError

s = "H" + str[1:] #✅ How to “modify” a string
s.upper()
s.lower()
s.replace("e","E")

a = "hello"
b = "Python"

a + " " + b #merge 

words = ["hello","python"]
print(" ".join(words))

name = "swalih"
age = 18

print(f"hello my name is {name} and age is just {age}")