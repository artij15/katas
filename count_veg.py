def count_veg(veg_list,veg_type):

    count=0
    for veg in veg_list:
        if veg['type'] == veg_type:
            count=count+veg['quantity']

    return veg_type, count 
print(count_veg([
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
], "leaf"))