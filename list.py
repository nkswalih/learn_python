fruits = ["apple","mango","banana","orange","pineapple"]

for fruit in fruits:
    print(fruit)

nums = [1,2,3,4,5]
print(nums[2]) #3
print(nums[:3]) #[1,2,3]
print(nums[::2]) #[1,3,5] steping
print(nums[1:4]) #[2,3,4] slicing

#change items in list

nums[4] = 32 #5
nums[1:3] = [10,23]
print(nums)

#method

nums.append(45)
print(nums) #[1, 10, 23, 4, 32, 45] add at end

nums.insert(3,90)
print(nums) #[1, 10, 23, 90, 4, 32, 45] add at index without remove anything

nums.extend([30,67]) #add multiple items in end [1, 10, 23, 90, 4, 32, 45, 30, 67]
print(nums)

#method to removing

nums.pop() #[1, 10, 23, 90, 4, 32, 45, 30] remove at end
nums.pop(2) #[1, 10, 90, 4, 32, 45, 30] remove index
nums.remove(30) #remove using values with in the list
nums.clear() #remove all
del nums[3] #delete that indexed value

num = [1,2,3,4,5]

for i in range(len(num)):
    print(i)

for index,values in enumerate(num): #enumarate is for itrate index and value at ones
    print(index,values)

#List Comprehension

#create list using cleaner way

square = [x*x for x in range(5)]

print(square) 

evens = [x for x in range(10) if x % 2 == 0]

print(evens)

result = ["even" if x % 2 == 0 else "odd" for x  in range(10)]
print(result)

list = [1,2,3,4,5,6,5,7,4,4]

list.sort(reverse=False)
print(list)

list.reverse()
list.count(5) #iterated value duplicated count
list.index(4)