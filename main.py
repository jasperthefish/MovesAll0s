# Write a program to move all 0’s to the end.

array = []
zero_array = []
alt_array = []

array_length = int(input("Enter the length of the array: "))
for a in range(array_length):
    element = int(input("Enter an integer: "))
    array.append(element)

count = 0

for i in range(len(array)):
    if array[i] == 0:
        count +=1
    else:
        alt_array.append(array[i])

for j in range(count):
    alt_array.append(0)

print(array)
print(alt_array)


