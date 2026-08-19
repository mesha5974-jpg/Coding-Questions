text = "python is a great language"
vowel ="aeionAEIOU"
count = 0
for char in text:
    if char in vowel:
        count+=1
print(count)