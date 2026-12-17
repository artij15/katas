def invoice_total(list,discount=0):
    total=0
    for item in list:
        total = total+item
    return total -total*discount/100

print(invoice_total([20,20],10))
        