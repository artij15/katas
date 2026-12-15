
def nc_max(numbers):
    max_num=0
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num
def nc_min(numbers):
    min_num = numbers[0]
    for num in numbers:
        if num < min_num:
            min_num = num
    return min_num


print(nc_max([1, 2, 81, 4, 78]))  # Example usage, should return 5
print(nc_min([1, 2, 81, 4, 78]))  # Example usage, should return 1
print(nc_max([]))

