s = input("Enter a string: ")
target = input("Enter character to search: ")

for i in range(len(s)):
    if s[i] == target:
        print("Character found at index:", i)
        break
else:
    print("Character not found")
