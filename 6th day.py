# Revision DAY6 : 27/11/2026

# Lesson 1 : Tuples

"""
A tuple is a collection of different data types which is ordered and unchangeable (immutable).Tuples are written 
with round brackets, (). Once a tuple is created, we cannot change its values. We cannot use add, insert, remove
methods in a tuple because it is not modifiable (mutable). Unlike list, tuple has few methods. Methods related 
to tuples:

- tuple(): to create an empty tuple
- count(): to count the number of a specified item in a tuple
- index(): to find the index of a specified item in a tuple
- + operator: to join two or more tuples and to create a new tuple
"""

# syntax
empty_tuple = ()
# or using the tuple constructor
empty_tuple = tuple()

#len(), indexing and slicing
fruits = ('banana', 'orange', 'mango', 'lemon')
print(len(fruits))  # 4
print(fruits[3])    # lemon
print(fruits[1:3])  # ('orange','mango')
print(fruits[1:2])  # ('orange',)

### Changing Tuples to Lists
# We can change tuples to lists and lists to tuples. Tuple is immutable if we want to modify a tuple we should change it to a list.

fruits = list(fruits)
print(fruits)     # ['banana', 'orange', 'mango', 'lemon']
fruits[0] = 'apple'
print(fruits)     # ['apple', 'orange', 'mango', 'lemon']
fruits = tuple(fruits)
print(fruits)     # ('apple', 'orange', 'mango', 'lemon')

### Checking an Item in a Tuple
print('orange' in fruits) # True


### Joining Tuples
# We can join two or more tuples using + operator

fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables)

### Deleting Tuples
# It is not possible to remove a single item in a tuple but it is possible to delete the tuple itself using _del_.

del(vegetables)
# print(vegetables)  -> vegetables is not defined

