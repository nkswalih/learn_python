tup = (1,2,3,4)

print(tup[2])
# tup[2] = 3 # we cannot change item its immutable❌

#for we can change the tuple use this '✅💕
#first change to list then➡️
temp = list(tup)
temp[2] = 7 #it will change and👌

#change into tuple again➡️

t = tuple(temp)
print(t) #its worked 😍

for i in t: 
    print(i)

for item in range(len(t)):
    print(t[item])

#this too itration is same but we have a main character enumarate✅

for index,value in enumerate(t):
    print(index,value) #this we caN ITRATE BOTH IN THERE🔥🔥

tuple = 1,2,3 #packing
a,b,c = tuple #unpacking
print(b)

x = 2, # this defines a tuple
tupl = (5)     # ❌ int
t2 = (5,)    # ✅ tuple


t3 = (2,3,4,1,1)
#methods
tup.count(1) #2
tup.index(4) #2 index

# mutate items in tuple that are allowed?
# yes
t = ([1, 2], 3)
t[0].append(4)  # allowed