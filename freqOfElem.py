list1 = [1,2,3,4,5,2,3,5,6]
freq = {}
for num in list1:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1

print(freq)
