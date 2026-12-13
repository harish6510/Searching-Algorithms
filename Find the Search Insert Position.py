arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter element: "))

low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2

    if arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print("Insert position:", low)
