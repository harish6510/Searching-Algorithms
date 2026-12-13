import math

arr = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter element: "))

n = len(arr)
step = max(1, math.isqrt(n))
prev = 0

while prev < n and arr[min(step, n) - 1] < target:
    prev = step
    step += max(1, math.isqrt(n))

result = -1

for i in range(prev, min(step, n)):
    if arr[i] == target:
        result = i
        break

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)
