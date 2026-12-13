arr = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter element: "))
count = 0

for i in arr:
    if i == target:
        count += 1

print("Number of occurrences:", count)
