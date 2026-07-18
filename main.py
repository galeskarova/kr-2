from src.aircraft_monitor import (
    Aeroplane,
    AeroplaneAPI,
    JSONSaver,
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_n,
    sort_aeroplanes,
)


def main():
    api = AeroplaneAPI()
    saver = JSONSaver()

    while True:
        print("\n=== Мониторинг самолётов ===")
        country = input("Введите название страны (или 'exit' для выхода): ").strip()
        if country.lower() == "exit":
            break

        try:
            bounds = api.get_country_bounds(country)
            print(f"Границы {country}: {bounds}")
            raw_data = api.get_aeroplanes(bounds)
            planes = Aeroplane.cast_to_object_list(raw_data)
            print(f"Получено {len(planes)} самолётов.")
        except Exception as e:
            print(f"Ошибка получения данных: {e}")
            continue

        # Сохраняем в JSON
        for p in planes:
            saver.add_aeroplane(p)
        print(f"Данные сохранены в {saver.filepath}")

        # Запрос действий
        while True:
            print("\nДоступные действия:")
            print("1. Топ N по высоте")
            print("2. Фильтр по стране регистрации")
            print("3. Топ N по скорости")
            print("4. Фильтр по диапазону высот")
            print("5. Вернуться к выбору страны")
            choice = input("Выберите действие (1-5): ").strip()

            if choice == "1":
                try:
                    n = int(input("Сколько самолётов показать? "))
                    sorted_planes = sort_aeroplanes(planes, by="altitude")
                    top = get_top_n(sorted_planes, n)
                    print("\nТоп по высоте:")
                    for p in top:
                        print(p)
                except ValueError:
                    print("Некорректное число.")

            elif choice == "2":
                countries = input("Введите страны через запятую: ").split(",")
                countries = [c.strip() for c in countries if c.strip()]
                filtered = filter_aeroplanes(planes, countries)
                print(f"Найдено {len(filtered)} самолётов:")
                for p in filtered:
                    print(p)

            elif choice == "3":
                try:
                    n = int(input("Сколько самолётов показать? "))
                    sorted_planes = sort_aeroplanes(planes, by="speed")
                    top = get_top_n(sorted_planes, n)
                    print("\nТоп по скорости:")
                    for p in top:
                        print(p)
                except ValueError:
                    print("Некорректное число.")

            elif choice == "4":
                alt_range = input("Введите диапазон высот (м), например 5000-10000: ")
                try:
                    ranged = get_aeroplanes_by_altitude(planes, alt_range)
                    print(f"Найдено {len(ranged)} самолётов.")
                    for p in ranged:
                        print(p)
                except Exception as e:
                    print(f"Ошибка: {e}")

            elif choice == "5":
                break
            else:
                print("Неверный ввод.")


if __name__ == "__main__":
    main()
