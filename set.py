a = set([1,2,3,4,5])
print(a)
b = set([4,5,6,7,8])    
print(b)


# Creating an empty set
c = set()
print(c)
print(type(c))

# set with list
d = set([1,2,3,4,5,5])
print(d)

# set with tuple 
e = set((1,2,3,4,5,5))
print(e)

# set with range()
f = set(range(1,11))
print(f)

# set with dictionary
g = set({1:'a', 2:'b', 3:'c'})
print(g)

# set with string
h = set("hello")
print(h)

# set with frozenset
i = frozenset([1,2,3,4,5,5,5])
print(i)
print(type(i))

# set with comprehension
j = {x*x for x in range(1,6)}
print(j)
print(type(j))

# set with nested set
k = {frozenset([1,2]), frozenset([3,4])}
print(k)
print(type(k))  


# set with mixed data types
l = {1, 2.5, 'hello', (1,2), frozenset([3,4])}
print(l)
print(type(l))


# set with boolean values
m = {True, False, 1, 0}
print(m)
print(type(m))  

# set with None
n = {None, 1, 2, 3}
print(n)
print(type(n))

# set with complex numbers
o = {1+2j, 3+4j, 5+6j}
print(o)
print(type(o))

# set with bytes
p = {b'hello', b'world'}
print(p)    
print(type(p))


# Accessing a Set in Python
s = {1, 2, 3, 4, 5}
print(s)
for item in s:
    print(item)
print(3 in s)
print(6 in s)
print(6 not in s)


# Removing Elements from the Set in Python
s = {1, 2, 3, 4, 5}
print(s)
s.remove(3) #will through an error if the element is not found
print(s)
s.discard(4) #will not through an error if the element is not found
print(s)
s.pop() #removes and returns an arbitrary element from the set
print(s)
s.clear() #removes all elements from the set
print(s)
del s   #deletes the set
# print(s)  # This will raise an error since s is deleted


# Typecasting Objects into Sets
# Typecasting list into set
lst = [1, 2, 3, 4, 5, 5]
s = set(lst)
print(s)

# Typecasting tuple into set
tup = (1, 2, 3, 4, 5, 5)    
s = set(tup)
print(s)

# Typecasting string into set
str1 = "hello"
s = set(str1)
print(s)

# Typecasting dictionary into set
d = {1:'a', 2:'b', 3:'c'}
s = set(d)
print(s)

# Typecasting range into set
r = range(1, 11)
s = set(r)
print(s)

# Typecasting frozenset into set
fs = frozenset([1, 2, 3, 4, 5, 5])
s = set(fs)
print(s)

# Typecasting set into set
s1 = {1, 2, 3, 4, 5}
s2 = set(s1)
print(s2)

# update in sets()
s1 = {1, 2, 3}
s2 = {3, 4, 5}
s1.update(s2) # adds elements of s2 to s1
print(s1)
s1.update([6,7], {8,9}) # can take multiple iterables
print(s1)

# union() method
s1 = {1, 2, 3}
s2 = {3, 4, 5}
s3 = s1.union(s2) # returns a new set with elements from both sets
print(s3)


# difference method()
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
s3 = s1.difference(s2) # returns a new set with elements in s1 but not in s2
print(s3)

# difference_update()	
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
s1.difference_update(s2) # removes elements of s2 from s1
print(s1)

# intersection() method
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
s3 = s1.intersection(s2) # returns a new set with elements common to both sets
print(s3)   

# intersection_update() method  
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
s1.intersection_update(s2) # updates s1 with elements common to both sets
print(s1)

# isdisjoint() method
s1 = {1, 2, 3}
s2 = {4, 5, 6}
print(s1.isdisjoint(s2)) # returns True if sets have no elements in common
s3 = {3, 4, 5}
print(s1.isdisjoint(s3)) # returns False if sets have elements in common

# issubset() method
s1 = {1, 2, 3}
s2 = {1, 2, 3, 4, 5}
print(s1.issubset(s2)) # returns True if s1 is a subset of s2
print(s2.issubset(s1)) # returns False if s2 is not a

# issuperset() method
s1 = {1, 2, 3, 4, 5}
s2 = {1, 2, 3}
print(s1.issuperset(s2)) # returns True if s1 is a superset of s2
print(s2.issuperset(s1)) # returns False if s2 is not a superset of s1

# symmetric_difference() method
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
s3 = s1.symmetric_difference(s2) # returns a new set with elements in either s1 or s2 but not in both
print(s3)

# symmetric_difference_update() method
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
s1.symmetric_difference_update(s2) # updates s1 with elements in either s1 or s2 but not in both
print(s1)

# copy() method
s1 = {1, 2, 3, 4, 5}
s2 = s1.copy() # returns a shallow copy of the set
print(s2)

# len() method
s = {1, 2, 3, 4, 5}
print(len(s)) # returns the number of elements in the set
# max() method
s = {1, 2, 3, 4, 5}
print(max(s)) # returns the maximum element in the set
# min() method
s = {1, 2, 3, 4, 5}
print(min(s)) # returns the minimum element in the set
# sum() method
s = {1, 2, 3, 4, 5}
print(sum(s)) # returns the sum of all elements in the set
# sorted() method
s = {5, 3, 1, 4, 2}
print(sorted(s)) # returns a new sorted list from the elements of the set
# any() method
s = {0, 1, 2, 3}
print(any(s)) # returns True if any element of the set is true
s = {0, 0, 0}
print(any(s)) # returns False if all elements are false
# all() method
s = {1, 2, 3}
print(all(s)) # returns True if all elements of the set are true
s = {1, 0, 3}
print(all(s)) # returns False if any element is false
s = set()
print(all(s)) # returns True for empty set
# enumerate() method    
s = {10, 20, 30}
for index, value in enumerate(s):
    print(index, value)









