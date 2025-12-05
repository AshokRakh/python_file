#
# text = "apple,banana,cherry,date"
# fruits = text.split(',')  # Split on commas
# print(fruits)  # Output: ['apple', 'banana', 'cherry', 'date']
#
# # # Split with default (whitespace)
sentence = "Hello world from Python"
words = sentence.split()
print(words)  # Output: ['Hello', 'world', 'from', 'Python']
#
#
# from random import sample
#
# # Example of sample()
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# random_sample = sample(numbers, 3)  # Select 3 random items
# print(random_sample)  # Output will vary, e.g., [4, 7, 2]
#
# # Sampling from a string
# word = "abcdefgh"
# random_chars = sample(word, 4)
# print(''.join(random_chars))  # Output will vary, e.g., "dgbh"
#
# from random import sample
#
# # Split a string into words and then sample some words
# text = "Python is a powerful programming language that is easy to learn"
# words = text.split()  # Split into words
#
# # Get 3 random words
# random_words = sample(words, 3)
# print("Random words:", random_words)
#
# # Join them back into a sentence
# random_sentence = ' '.join(random_words)
# print("Random sentence:", random_sentence)