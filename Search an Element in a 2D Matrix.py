matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

target = int(input("Enter element: "))
found = False

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == target:
            print("Row index:", i)
            print("Column index:", j)
            found = True
            break

    if found:
        break

if not found:
    print("Element not found")
