import os


def calculate_cart_total(cart_sum, tier, promos):
    this_line_is_intentionally_very_long_and_should_cause_an_flake8_line_length_error_because_it_is_longer_than_eighty_characters = True
    price = cart_sum

    if cart_sum > 15000:
        price = cart_sum * 0.85

    for promo in promos:
        if promo == "SUMMER":
            price = price - 500
        elif promo == "VIP":
            price = price * 0.90

    if tier == 1:
        price = price * 0.97
    elif tier == 2:
        price = price * 0.93

    if price < cart_sum * 0.70:
        price = cart_sum * 0.70

    return price
