from order_veg import order_veg


def test_order_veg_empty():
    assert order_veg([]) == []

def test_order_veg_single():
    veg = [{"name": "Carrot", "type": "root", "quantity": 5}]
    assert order_veg(veg) == veg

def test_order_veg_sorts_by_quantity():
    assert order_veg([
        {"name": "Parsnip", "type": "root", "quantity": 4},
        {"name": "Broccoli", "type": "brassica", "quantity": 1},
        {"name": "Carrot", "type": "root", "quantity": 5},
        {"name": "Onion", "type": "bulb", "quantity": 3},
        {"name": "Chard", "type": "leaf", "quantity": 3},
        {"name": "Runner beans", "type": "legume", "quantity": 8}
    ]) == [
        {"name": "Broccoli", "type": "brassica", "quantity": 1},
        {"name": "Onion", "type": "bulb", "quantity": 3},
        {"name": "Chard", "type": "leaf", "quantity": 3},
        {"name": "Parsnip", "type": "root", "quantity": 4},
        {"name": "Carrot", "type": "root", "quantity": 5},
        {"name": "Runner beans", "type": "legume", "quantity": 8}
    ]

def test_order_veg_does_not_mutate_input():
    veg = [
        {"name": "Carrot", "type": "root", "quantity": 5},
        {"name": "Broccoli", "type": "brassica", "quantity": 1}
    ]
    original = list(veg)
    result = order_veg(veg)
    assert veg == original
    assert result is not veg
