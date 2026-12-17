def nc_range(args):
    #print(args, len)
    return_list=[]
    
    if len(args)==1:
        length=args[0]
        start_value=0
        step_value=1
    elif len(args)==2:
        length=args[0]
        start_value=args[1]
        step_value=1
    elif len(args)==3:
        length=args[0]
        start_value=args[1]
        step_value=args[2]
    else:
        return ("Error...Invalid no. of arguments")
    print('values', start_value,step_value,length)
    current=start_value
    for _ in range(length):
        return_list.append(current)
        current=current+step_value

    return (return_list)

print(nc_range([5]))
print(nc_range([100]))
print(nc_range([5,2]))
print(nc_range([5,22,2]))