def get_distinct_letters(word1, word2):
    return sorted(set(word1) ^ set(word2))


print(get_distinct_letters("hello", "world"))