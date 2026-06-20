import pytest

from app.calculator import calculate_discount, calculate_total


def test_calculate_total() -> None:
    assert calculate_total(10.0, 3) == 30.0


def test_calculate_total_with_decimal_price() -> None:
    assert calculate_total(19.99, 3) == 59.97


def test_calculate_total_rejects_negative_price() -> None:
    with pytest.raises(ValueError, match="Cena nie może być ujemna"):
        calculate_total(-10.0, 2)


def test_calculate_total_rejects_zero_quantity() -> None:
    with pytest.raises(
        ValueError,
        match="Liczba produktów musi być większa od zera",
    ):
        calculate_total(10.0, 0)


def test_calculate_discount() -> None:
    assert calculate_discount(100.0, 20.0) == 80.0


def test_calculate_discount_without_discount() -> None:
    assert calculate_discount(100.0, 0.0) == 100.0


def test_calculate_discount_equal_to_one_hundred() -> None:
    assert calculate_discount(100.0, 100.0) == 0.0


@pytest.mark.parametrize("discount", [-1.0, 101.0])
def test_calculate_discount_rejects_invalid_value(
    discount: float,
) -> None:
    with pytest.raises(
        ValueError,
        match="Rabat musi mieścić się w zakresie od 0 do 100",
    ):
        calculate_discount(100.0, discount)
