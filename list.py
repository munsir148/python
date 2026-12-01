numbers = [-5, 2, -1, 8, 3, -7]
positive = [x for x in numbers if x > 0]
print(positive)

numbers = [1, 2, 3, 4, 5]
squares = [x*x for x in numbers]
print(squares)

word = "education"
vowels = [x for x in word if x in "aeiou"]
print(vowels)

word = "munsir"
ordinal = [ord(x) for x in word]
print(ordinal)
