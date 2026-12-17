def nc_range(length, start=0, step=1):
    result = []
    current = start

    for _ in range(length):
        result.append(current)
        current += step

    return result


print(nc_range(10000,0,2))
