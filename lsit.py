# list1 = [10,20,20,40,2,400]
# larget = list1[0]
# # print(larget)
# smallest = list1[0]
# # print(smallest)
# for item in list1:
#     print(item)
#     if item > larget:
#         larget = item
#     if item < smallest:
#         smallest = item

# print(smallest)
# print(larget)

# Reverse a list without using reverse() or slicing.
# list1 = [10,20,20,40,2,400]
# rev_list = []
# for item in range((len(list1)-1),-1,-1):
#     rev_list.append(list1[item])

# print(rev_list)
# print(list1[::-1])

# Find the second-largest number in a list.
# list = [10,20,30]
# largest = list[0]
# smallest = list[0]
# for item in list:
#     if item > largest:
#         largest = item
#     if item < smallest:
#         smallest = item
# print(f" largest no in the string is {largest}")
# print(f" smallest no in the string is {smallest}")

# list = [10,20,30]
# list.sort()
# print(list)
# print(list[1])

# Count the frequency of each element in a list.
list = [1,2,3,4,5,1,23,4,45,44]
new_lsit = []
for item in list:
   new_lsit.append([item,":",list.count(item)])

print(new_lsit)    
print(list.count(1))



