def exponential_search(arr, target):
    n = len(arr)

    if n == 0:
        return -1

    if arr[0] == target:
        return 0

    i = 1

    while i < n and arr[i] <= target:
        i *= 2

    low = i // 2
    high = min(i, n - 1)

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter element: "))

result = exponential_search(arr, target)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)
