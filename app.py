# 1
words = ['lorem', 'ipsum', 'dolor', 'sit', 'amet']

text_length = int(input("Saralamoqchi bo'lgan matn uzunligini kiriting: "))

filter_length = list(filter(lambda word: len(word) > text_length, words))

print(filter_length)


# 2
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 17]

prime_nums = list(filter(lambda num: num > 1 and all(num % i != 0 for i in range(2, int(num ** 0.5) + 1)), numbers))

print(prime_nums)


# 3
words = ['Salom', 'Hello', 'Hello World']

filtered_words = list(filter(lambda word: " " not in word, words))

print(filtered_words)


# 4
words = ['apple', 'mix', 'juice', 'computer']

letter = input("Enter a letter: ").lower()

filtered_words = list(filter(lambda word: word.startswith(letter), words))

print(filtered_words)


# 5
words = ['apple', 'mix', 'juice', 'computer']

even_words = list(filter(lambda word: len(word) % 2 == 0, words))

print(even_words)
