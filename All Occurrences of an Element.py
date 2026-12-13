arr = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter element: "))
positions = []

for i in range(len(arr)):
    if arr[i] == target:
        positions.append(i)

if positions:
    print("Element found at indices:", positions)
else:
    print("Element not found")
