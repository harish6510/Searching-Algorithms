def binary_search(arr, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, mid + 1, high, target)
    else:
        return binary_search(arr, low, mid - 1, target)


arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter element: "))

result = binary_search(arr, 0, len(arr) - 1, target)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)
