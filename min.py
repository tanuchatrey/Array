# without built in function

arr = [10, 50, 20, 80, 30]

minimum = arr[0]

for i in range(1, len(arr)):
    if arr[i] < minimum:
        minimum = arr[i]

print("Minimum element in array:", minimum)

# with built in function

arr = [10, 50, 20, 80, 30]

minimum = min(arr)

print("Minimum element:", minimum)
