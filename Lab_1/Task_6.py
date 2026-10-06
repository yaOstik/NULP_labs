var_start = int(input("Введіть початкове число: "))
var_end = int(input("Введіть кінцеве число: "))
total_result = None

for number in range(var_start, var_end + 1):
    if number % 7 == 0:
        total_result = number
        break

if total_result is not None:
    print(f"Відповідь: {total_result}")
else:
    print("Числа, що ділиться на 7, не знайдено")
