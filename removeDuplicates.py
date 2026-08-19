list1 = [1,2,4,5,1,2,4]
unique = []

for i in list1:
    if i not in unique:
        unique.append(i)
print(unique)