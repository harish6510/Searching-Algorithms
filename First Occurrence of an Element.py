arr = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter element: "))

for i in range(len(arr)):
    if arr[i] == target:
        print("First occurrence:", i)
        break
else:
    print("Element not found")
