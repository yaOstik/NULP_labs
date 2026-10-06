var_start = int(input("Введіть ваше початкове число"))
var_end = int(input("Введіть ваше кінечне число"))
total_result: int = 0
for number in range(var_start, var_end + 1):
    if number % 3 == 0 : continue
    if number % 5 == 0 : continue
    if number % 2 == 0: total_result += number*number
    else:
       total_result -= number
print (f"Ваш результат: {total_result}")