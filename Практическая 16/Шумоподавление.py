words = input("Введите слова: ").split()
unique_words = set(words)

print("Количество:", len(unique_words))
print("Слова:", *sorted(unique_words))