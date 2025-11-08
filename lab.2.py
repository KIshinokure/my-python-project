# Задание 1

# def console_calculator():
#     print("Доступные операции: +, -, *, /")
#     print("Для выхода введите 'exit'")
#
#     while True:
#         try:
#             operation = input("\nВведите операцию (+, -, *, /): ").strip()
#
#             if operation.lower() == 'exit':
#                 print("До свидания!")
#                 break
#
#             if operation not in ['+', '-', '*', '/']:
#                 print("Ошибка: Неверная операция!")
#                 continue
#
#             num1 = float(input("Введите первое число: "))
#             num2 = float(input("Введите второе число: "))
#
#             expression = f"{num1} {operation} {num2}"
#
#             if operation == '+':
#                 result = num1 + num2
#             elif operation == '-':
#                 result = num1 - num2
#             elif operation == '*':
#                 result = num1 * num2
#             elif operation == '/':
#                 if num2 == 0:
#                     print("Ошибка: Деление на ноль!")
#                     continue
#                 result = num1 / num2
#
#             print(f"Результат: {num1} {operation} {num2} = {result}")
#
#         except ValueError:
#             print("Ошибка: Введите корректные числа!")
#         except Exception as e:
#             print(f"Ошибка: {e}")
#
#
# if __name__ == "__main__":
#     console_calculator()

#TAsk2

# def binary_search(arr, target):
#     left = 0
#     right = len(arr) - 1
#
#     while left <= right:
#         mid = (left + right) // 2
#         print(f"Левая граница: {left}, правая граница: {right}, середина: {mid}, элемент: {arr[mid]}")
#
#         if arr[mid] == target:
#             print(f"Элемент {target} найден на позиции {mid}")
#             return mid
#         elif arr[mid] < target:
#             print(f"Элемент {arr[mid]} меньше {target}, ищем в правой части")
#             left = mid + 1
#         else:
#             print(f"Элемент {arr[mid]} больше {target}, ищем в левой части")
#             right = mid - 1
#
#     print(f"Элемент {target} не найден в массиве")
#     return -1
#
#
# def main():
#
#     arr = list(map(int, input("Введите отсортированный массив чисел через пробел: ").split()))
#     target = int(input("Введите число для поиска: "))
#
#     print(f"\nМассив: {arr}")
#     print(f"Ищем элемент: {target}")
#
#     result = binary_search(arr, target)
#
#     if result != -1:
#         print(f"\nЭлемент найден на позиции: {result}")
#     else:
#         print("\nЭлемент не найден")
#
#
# if __name__ == "__main__":
#     main()

#NAsk 3

# def sum_odd_numbers(n):
#     total = 0
#     for i in range(1, n + 1, 2):
#         total += i
#         print(f"Добавляем {i}, текущая сумма: {total}")
#     return total
#
#
# def main():
#     n = int(input("Введите число N: "))
#
#     print(f"\nСумма всех нечётных чисел от 1 до {n}:")
#     result = sum_odd_numbers(n)
#
#     print(f"\nФинальная сумма: {result}")
#
#
# if __name__ == "__main__":
#     main()
