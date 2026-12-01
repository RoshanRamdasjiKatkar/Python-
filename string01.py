#Find duplicate characters in a string Sets, dictionaries
name1 = "roshan Katkar"
# name1 = input("Eneter the word:")
frequency = {}
print(name1)
print(frequency)    
for i in name1:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1
print(frequency)