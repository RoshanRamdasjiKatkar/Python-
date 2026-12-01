'''
set1 = {1,2,3,4,5}
print(set1)

# Empty set
empty_Set = set()
empty_Set.add(12)
print(empty_Set)

#Given a list [1,2,2,3,3,4,5,5], remove all duplicates.
list = [1,2,2,3,3,4,5,5]
print(set(list))
for item in set(list):
    print(item,list.count(item))
'''

#Add multiple elements [40,50,60] to an existing set.
set3 = {1,2,3,4,5}
set3.remove(1)
set3.discard(1000000)
set3.pop()
# set3.update([10,100,1000])
print(set3)

