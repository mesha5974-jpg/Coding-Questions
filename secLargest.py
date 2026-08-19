list1 = [12,34,11,23,121,56]
largest = -1
sec_largest = -1
for i in list1:
    if i >largest:
        sec_largest = largest
        largest = i
    elif i>sec_largest and i != largest:
        sec_largest = i

print(sec_largest)