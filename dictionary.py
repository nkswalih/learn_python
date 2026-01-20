dict = {
    "user":"swalih",
    "age":18,
    "place":"perunthallur",
    "pincode":676102,
    "is_Active":True

}
dict["is_Active"] = False #change dict items
print(dict.get("user")) #get items from dict

dict["email"] = "swalih@gmail.com" #add dictionary item

# methods
dict.get("user")
dict.update({"city":"Tirur","country":"India"}) #add multiple key-value pairs into dict
dict.pop("age") #age will removed from dict
dict.popitem() #remove last inserted item
dict.clear() #remove all


#itrating dictionary
user = {
    "user":"swalih",
    "age":18,
    "place":"perunthallur",
    "pincode":676102,
    "is_Active":True

}
# loop keys
for key in user:
    print(key)

# loop values

for value in user.values():
    print(value)

# loop key and value both
for key,value in user.items():
    print(key,value)

# Dictionary Comprehension
squares = {x: x*x for x in range(5)}

#condition 
evens = {x: x*x for x in range(10) if x % 2 == 0}

#all important method 
user.keys() #all keys get dict_keys(['user', 'age', 'place', 'pincode', 'is_Active'])
user.values() #all values get like dict_values(['swalih', 18, 'perunthallur', 676102, True])
user.items() #all items key and value dict_items([('user', 'swalih'), ('age', 18), ('place', 'perunthallur'), ('pincode', 676102), ('is_Active', True)])
user2 = user.copy() #shallow copy form
# user.setdefault() 

help(user)

dicti = {"name":"swalih","age":18}
ls = list(dicti.items())
for i in ls:
    if i[0] == "age":
        a=list(i)
        print(a)
        a[0] = "sdfg"
        print(a)
        b=tuple(a)
        ls[1] = b
c=dict(ls)
print(c)

User = {
    "name":"john",
    "age":0
}

if User["name"] == "john" or User["name"] == "wick" and User["age"] >= 2:
    print("Yes Welcome")
else:
    print("ok, lets breakup")

char = "hello"
dec = {}

for i in char:
    if i in dec:
        dec[i] += 1
    else:
        dec[i] = 1
print(dec) #{'h': 1, 'e': 1, 'l': 2, 'o': 1}
        