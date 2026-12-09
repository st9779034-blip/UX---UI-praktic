import sys


def print_header(title):
    print("\n" + "=" * 50)
    print(f" {title.center(46)} ")
    print("=" * 50)


def get_positive_float(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val < 0:
                print("Помилка: Площа не може бути від'ємною!")
                continue
            return val
        except ValueError:
            print("Помилка: Введіть числове значення!")


def convert_from_m2():
    print_header("КОНВЕРТАЦІЯ З м²")
    val = get_positive_float("Введіть значення в м²: ")
    ha = val / 10000.0
    km2 = val / 1000000.0
    print("\nРезультат:")
    print(f"• {val} м² = {ha:.6f} га")
    print(f"• {val} м² = {km2:.6f} км²")


def convert_from_ha():
    print_header("КОНВЕРТАЦІЯ З ГЕКТАРІВ (га)")
    val = get_positive_float("Введіть значення в га: ")
    m2 = val * 10000.0
    km2 = val / 100.0
    print("\nРезультат:")
    print(f"• {val} га = {m2:.2f} м²")
    print(f"• {val} га = {km2:.4f} км²")


def convert_from_km2():
    print_header("КОНВЕРТАЦІЯ З км²")
    val = get_positive_float("Введіть значення в км²: ")
    m2 = val * 1000000.0
    ha = val * 100.0
    print("\nРезультат:")
    print(f"• {val} км² = {m2:.2f} м²")
    print(f"• {val} км² = {ha:.2f} га")


def menu_conversion():
    while True:
        print_header("МЕНЮ КОНВЕРТАЦІЇ ПЛОЩ")
        print("1. Квадратні метри (м²) -> га, км²")
        print("2. Гектари (га) -> м², км²")
        print("3. Квадратні кілометри (км²) -> м², га")
        print("0. Назад до головного меню")
        print("-" * 50)

        choice = input("Оберіть пункт (0-3): ").strip()

        if choice == '1':
            convert_from_m2()
        elif choice == '2':
            convert_from_ha()
        elif choice == '3':
            convert_from_km2()
        elif choice == '0':
            break
        else:
            print("Некоректний вибір. Спробуйте ще раз.")

        input("\nНатисніть Enter для продовження...")


def menu_theory():
    while True:
        print_header("ТЕОРЕТИЧНИЙ МАТЕРІАЛ")
        print("1. Формули та коефіцієнти")
        print("2. Що таке м², га та км²?")
        print("0. Назад до головного меню")
        print("-" * 50)

        choice = input("Оберіть пункт (0-2): ").strip()

        if choice == '1':
            print("\n--- Основні співвідношення ---")
            print("• 1 м²  = 0.0001 га = 0.000001 км²")
            print("• 1 га  = 10 000 м² = 0.01 км²")
            print("• 1 км² = 1 000 000 м² = 100 га")

        elif choice == '2':
            print("\n--- Визначення ---")
            print("• Квадратний метр (м²) — базова одиниця площі в системі SI.")
            print("• Гектар (га) — позасистемна одиниця, що дорівнює площі квадрата 100м х 100м.")
            print("• Квадратний кілометр (км²) — площа квадрата зі стороною 1 км.")

        elif choice == '0':
            break
        else:
            print("Некоректний вибір.")

        input("\nНатисніть Enter для продовження...")


def show_author():
    print_header("ІНФОРМАЦІЯ ПРО АВТОРА")
    print("Виконав: [Бойко Іван]")
    print("Група: [ПД-23]")
    print("Спеціальність: Інженерія програмного забезпечення")
    print("Рік: 2026")
    input("\nНатисніть Enter для повернення...")


def main():
    while True:
        print_header("ГОЛОВНЕ МЕНЮ: КОНВЕРТЕР ПЛОЩ")
        print("1. Конвертація площ")
        print("2. Теоретичний матеріал")
        print("3. Про автора")
        print("4. Вихід з програми")
        print("-" * 50)

        choice = input("Зробіть вибір (1-4): ").strip()

        if choice == '1':
            menu_conversion()
        elif choice == '2':
            menu_theory()
        elif choice == '3':
            show_author()
        elif choice == '4':
            print("\nДякуємо за використання програми! До побачення.")
            sys.exit()
        else:
            print("Некоректний вибір! Натисніть число від 1 до 4.")
            input("\nНатисніть Enter для продовження...")


if __name__ == "__main__":
    main()