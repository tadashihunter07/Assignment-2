import math


def unit_price_usd_per_m2(diameter_cm: float, price_usd: float) -> float:
    radius_m = (diameter_cm / 100.0) / 2.0
    area_m2 = math.pi * radius_m * radius_m
    return price_usd / area_m2


def main() -> None:
    d1 = float(input("Enter diameter of pizza 1 (cm): "))
    p1 = float(input("Enter price of pizza 1 (USD): "))

    d2 = float(input("Enter diameter of pizza 2 (cm): "))
    p2 = float(input("Enter price of pizza 2 (USD): "))

    u1 = unit_price_usd_per_m2(d1, p1)
    u2 = unit_price_usd_per_m2(d2, p2)

    if u1 < u2:
        print("Pizza 1 provides better value for money.")
    elif u2 < u1:
        print("Pizza 2 provides better value for money.")
    else:
        print("Both pizzas provide the same value for money.")


if __name__ == "__main__":
    main()