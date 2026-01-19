SIZE_LIMIT_CM = 42


def check_zander_size() -> None:
    length_cm = float(input("Enter the length of the zander (cm): "))

    if length_cm >= SIZE_LIMIT_CM:
        print("The fish meets the size limit. You may keep it.")
        return

    short_by = SIZE_LIMIT_CM - length_cm
    print("The fish is too small. Release it back into the lake.")
    print(f"It is {short_by:.1f} cm below the size limit.")


def main() -> None:
    check_zander_size()


if __name__ == "__main__":
    main()
