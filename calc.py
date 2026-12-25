def calculator():
    print("=== Калькулятор в Termux ===")
    print("Доступные операции: +, -, *, /")
    print("Для выхода введите 'q'")

    while True:
        expression = input("\nВведите пример (например, 2 + 2): ")
        
        if expression.lower() == 'q':
            print("Выход из калькулятора. Пока!")
            break

        try:
            # Используем eval для простого вычисления выражения
            # (для личного использования в терминале это безопасно)
            result = eval(expression)
            print(f"Результат: {result}")
        except ZeroDivisionError:
            print("Ошибка: Деление на ноль!")
        except Exception as e:
            print(f"Ошибка ввода: проверьте правильность выражения.")

if __name__ == "__main__":
    calculator()
