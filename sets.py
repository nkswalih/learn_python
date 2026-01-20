set = {1,2,2,3,4,5,6,6} #A set is an unordered, mutable collection that stores unique elements.
# 📌 No duplicates
# 📌 No index
# 📌 Unordered

# 2️⃣ Why Sets are used

# Remove duplicates

# Fast membership checking

# Mathematical set operations

# Efficient comparisons

#Access sets item
# set[0]  # ❌ TypeError

# ✅ Access using loop
for item in set:
    print(item) #📌 Order is not guaranteed.

# check if exist
# ✅ Membership test
if 2 in set:
    print("Found")

set.add(5) #add one element
set.update([4,5,6]) #add multiple items update() accepts list, tuple, set.
set.remove(3) #❌ Error if item not found.
set.discard(10) #remove item ✔ No error if missing.
set.pop() #removes randdom item
set.clear() #clear all

a = {1,2,3,4,5}
b = {3,5,6}
a.union(b) #{1,2,3,4,5,6}
a.intersection(b) #{3,5}
a.difference(b) #{1,2}
a.symmetric_difference(b) #{1,2,4,5}

# a | b   # union
# a & b   # intersection
# a - b   # difference
# a ^ b   # symmetric difference

fs = frozenset([1, 2, 3]) #❌immutable