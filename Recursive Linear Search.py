def search(arr, target, index):
    if index == len(arr):
        return -1

    if arr[index] == target:
        return index

    return search(arr, target, index + 1)


arr = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter element: "))

result = search(arr, target, 0)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)
