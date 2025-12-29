l=[3,5,6,7,3,4,6,9,6]
l2=[3,5,6,7,40,20]
# print(type(l))

# append():It adds the entire item as a single element at the end of the list.
# l.append(40)

#extend() : It adds each element of the given iterable (like list, tuple, string) to the original list individually.
# l.extend([80,90])
# print(l)

# Inserts the element at the specified index.
# l.insert(1,99)
# print(l)

# Removes the first occurrence of the specified element.
# l.remove(6)
# print(l)

# clear() is used to remove all elements from a list, leaving it empty.
# # print("clear:",l.clear())

# count() is used to find how many times a specific element appears in a list
# c=l.count(3)
# print(c)

# union operaation : Combines all unique elements from both sets. 
s1=set(l)
s2=set(l2)
u=s1.union(s2)
print(list(u))

#  insersation operation : Intersection gives only the elements that exist in both sets

i=s1.intersection(s2)
print("intersection: ",list(i))
