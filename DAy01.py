# Find the largest number in a list without using max()
'''

list1 = [10,11,22,1,2,3,4,5,6,7,8]
#Using max function
print(max(list1))

#approch02
largest = list1[0]
for item in list1:
    if item > largest:

        largest = item
print(largest)

#approch
list4 = sorted(list1)
length = len(list4)
print(list4[length-1])


# Count the frequency of each element in a list
list = [1,2,3,4,1,2,3,4,4,5,6,7,5,6,7,8,1,1,1]
set1 = set(list)
print(type(set1))
#Approch02
# print(list.count(1))
for item in set1:
    print(item,list.count(item))
    
#approch02
'''

# # Remove duplicate elements from a list without using set()
# list = [1,2,3,4,1,2,3,4,4,5,6,7,5,6,7,8,1,1,1,1,111111]
# list1 = []
# for item in list:
#     if item not in list1:
#         list1.append(item)
# print(list1)

# # Reverse a string without using slicing
# print(list[::-1])
# Check whether a string is a palindrome
list1 = [1,2,1]
list2 = list1[::-1]
print(list2)
if list1 == list2:
    print("Palimdrome")
else:
    print("not palimdrome")
    
# Count the frequency of each character in a string
# Find common elements between two lists
# Check whether a number is prime
# Print the Fibonacci series up to n terms