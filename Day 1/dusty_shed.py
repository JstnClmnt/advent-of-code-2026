# 

input_ids = list()
with open("input.txt","r") as file:
    input_ids = file.read().split("\n")

print("Length of Input: ",len(input_ids))
unique_ids = set(input_ids)
print("Length of Unique IDs:",len(unique_ids))

unique_frequency = {}
for unique in input_ids:
    if unique in unique_frequency:
        unique_frequency[unique] += 1
    else:
        unique_frequency[unique] = 1

unique_frequency = dict(sorted(unique_frequency.items(), key=lambda item: item[1],reverse=True))
print(unique_frequency)
top_3 = list(map(int,unique_frequency))[:3]
print(top_3)

product_top_3 = 1

for x in top_3:
    product_top_3 *= x

print("Top 3",product_top_3)

least_3 = list(map(int,unique_frequency))[-3:]
print(least_3)

product_least_3 = 1

for x in least_3:
    product_least_3 *= x

print("Least 3",product_least_3)


