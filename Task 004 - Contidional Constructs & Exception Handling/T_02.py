print("E-Commerce Discount & Free Shipping")

cart_total = 45
is_vip = True
promo_code = "SAVE10"
is_guest = False


if cart_total >= 50 or is_vip:
    print("You get free shipping!")
else:
    print("Standard shipping applies.")


if promo_code and not is_guest:
    print("You get a 10% discount!")
else:
    print("No discount applied.")