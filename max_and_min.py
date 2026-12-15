
nc_max([3, 7, 2, 9, 4])
nc
def nc_max((numbers):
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