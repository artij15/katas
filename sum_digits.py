
def sum_digits(num):
    str_num = str(num)
    total = 0
    for digit in str_num:
        total += int(digit)
    return total

print(sum_digits(1234))  # Example usage, should return