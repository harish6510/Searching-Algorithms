s = input("Enter a sentence: ")
target = input("Enter word to search: ")

words = s.split()

for i in range(len(words)):
    if words[i] == target:
        print("Word found at position:", i + 1)
        break
else:
    print("Word not found")
