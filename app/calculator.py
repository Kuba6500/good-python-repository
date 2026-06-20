def calculate_total(price: float, quantity: int) -> float:

    if price < 0:
        raise ValueError("Cena nie może być ujemna.")

    if quantity < 1:
        raise ValueError("Liczba produktów musi być większa od zera.")

    return round(price * quantity, 2)


def calculate_discount(total: float, discount_percent: float) -> float:

    if total < 0:
        raise ValueError("Cena całkowita nie może być ujemna.")

    if not 0 <= discount_percent <= 100:
        raise ValueError("Rabat musi mieścić się w zakresie od 0 do 100.")

    discount_value = total * discount_percent / 100
    return round(total - discount_value, 2)
