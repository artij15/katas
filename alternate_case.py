def alternate_case(text):
    result = []
    upper = True  # start with a capital

    for char in text:
        if char.isalpha():
            result.append(char.upper() if upper else char.lower())
            upper = not upper  # flip for the next letter
        else:
            result.append(char)  # keep spaces and punctuation as they are

    return "".join(result)

print(alternate_case("hello world"))