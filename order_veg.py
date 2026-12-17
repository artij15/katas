
def myFunc(e):
  return e['quantity']


def order_veg(veg_list):
    veg_list.sort(key=myFunc)
    #veg_list.sorted(veg_list,key=myFunc)
    return veg_list




print(order_veg([
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8
}]))
