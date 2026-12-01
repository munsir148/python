line = input("Enter a line: ")

words = line.split()

for word in set(words):
    print(word, ":", words.count(word))
