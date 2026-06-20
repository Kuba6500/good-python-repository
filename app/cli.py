import argparse

from app.calculator import calculate_discount, calculate_total


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Oblicz koszt zakupu produktu.")

    parser.add_argument(
        "price",
        type=float,
        help="Cena jednej sztuki produktu.",
    )

    parser.add_argument(
        "quantity",
        type=int,
        help="Liczba kupowanych produktów.",
    )

    parser.add_argument(
        "--discount",
        type=float,
        default=0,
        help="Opcjonalny rabat procentowy.",
    )

    return parser


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()

    try:
        total = calculate_total(args.price, args.quantity)
        final_price = calculate_discount(total, args.discount)
    except ValueError as error:
        parser.error(str(error))

    print(f"Cena przed rabatem: {total:.2f} zł")
    print(f"Rabat: {args.discount:.2f}%")
    print(f"Cena końcowa: {final_price:.2f} zł")


if __name__ == "__main__":
    main()
