
def are_ordered(numbers):
    if not numbers:
        return False
    for i in range(1,len(numbers)):
        if numbers[i] < numbers[i-1]:
                return False

    return True

print("List is" , are_ordered([2,3,7,8]))