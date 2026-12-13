arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter element: "))

low = 0
high = len(arr) - 1
result = -1

while low <= high and arr[low] <= target <= arr[high]:

    if arr[low] == arr[high]:
        if arr[low] == target:
            result = low
        break

    pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])

    if arr[pos] == target:
        result = pos
        break
    elif arr[pos] < target:
        low = pos + 1
    else:
        high = pos - 1

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)
