arr = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter element: "))

for i in range(len(arr) - 1, -1, -1):
    if arr[i] == target:
        print("Last occurrence:", i)
        break
else:
    print("Element not found")
