# import matplotlib
#
# matplotlib.use('Agg')
# import matplotlib.pyplot as plt
#
#
# def plot_custom_points():
#     n = int(input("Сколько точек вы хотите ввести? "))
#
#     x_points = []
#     y_points = []
#
#     print(f"\nВведите {n} точек:")
#     for i in range(n):
#         x = float(input(f"Точка {i + 1} - x: "))
#         y = float(input(f"Точка {i + 1} - y: "))
#         x_points.append(x)
#         y_points.append(y)
#
#     # Создаем график
#     plt.figure(figsize=(10, 6))
#     plt.plot(x_points, y_points, 'bo-', linewidth=2, markersize=8, label='Введенные точки')
#
#     # Настройки графика
#     plt.title('График по введенным точкам')
#     plt.xlabel('x')
#     plt.ylabel('y')
#     plt.grid(True, alpha=0.3)
#     plt.legend()
#
#     # Добавляем подписи к точкам
#     for i, (x, y) in enumerate(zip(x_points, y_points)):
#         plt.text(x, y, f'  ({x}, {y})', fontsize=10)
#
#     # Сохраняем график
#     plt.savefig('custom_graph.png')
#     print("График сохранен в файл 'custom_graph.png'")
#
#
# if __name__ == "__main__":
#     plot_custom_points()

#TSk2

import json


def simple_json_serialization():
    print("=== СЕРИАЛИЗАЦИЯ В JSON ===")

    # Создаем простой словарь с данными
    data = {}

    data['имя'] = input("Введите ваше имя: ")
    data['возраст'] = int(input("Введите ваш возраст: "))
    data['город'] = input("Введите ваш город: ")

    # Сериализуем в JSON с красивым форматированием
    json_string = json.dumps(data, ensure_ascii=False, indent=4)

    print("\n" + "=" * 40)
    print("СЕРИАЛИЗОВАННЫЕ ДАННЫЕ В JSON:")
    print("=" * 40)
    print(json_string)

    # Показываем обратный процесс (десериализацию)
    print("\n" + "=" * 40)
    print("ДЕСЕРИАЛИЗАЦИЯ ИЗ JSON:")
    print("=" * 40)

    # Преобразуем JSON обратно в Python объект
    python_obj = json.loads(json_string)
    print("Данные снова в Python формате:")
    for key, value in python_obj.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    simple_json_serialization()