import random
import string


def generate_password(length=12, use_digits=True, use_symbols=True):
    chars = string.ascii_letters

    if use_digits:
        chars += string.digits

    if use_symbols:
        chars += "!@#$%^&*()-_=+?"

    password = "".join(random.choice(chars) for _ in range(length))
    return password


def main():
    print("=== Генератор паролей ===")

    try:
        length = int(input("Длина пароля: "))
    except ValueError:
        print("Нужно ввести число.")
        return

    digits_input = input("Добавить цифры? (y/n): ").strip().lower()
    symbols_input = input("Добавить символы? (y/n): ").strip().lower()

    use_digits = digits_input == "y"
    use_symbols = symbols_input == "y"

    password = generate_password(length, use_digits, use_symbols)

    print("\nТвой пароль:")
    print(password)


if __name__ == "__main__":
    main()