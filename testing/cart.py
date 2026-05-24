def add_item(cart, item):
    cart.append(item)
    return cart

def remove_item(cart, item):
    if item in cart:
        cart.remove(item)
    return cart

def get_total_items(cart):
    return len(cart)

def item_exists(cart, item):
    return item in cart

def clear_cart(cart):
    cart.clear()
    return cart
